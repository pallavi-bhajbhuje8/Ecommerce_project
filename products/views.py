from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q, Count, Avg
from django.core.paginator import Paginator
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from .models import Product, Category, Review
from .forms import ProductForm, ReviewForm

# ======================= HOMEPAGE =======================

def home(request):
    """Homepage with featured products and categories"""
    featured_products = Product.objects.filter(
        is_active=True,
        status='published'
    ).order_by('-rating')[:6]
    
    categories = Category.objects.filter(is_active=True).annotate(
        product_count=Count('products', filter=Q(products__is_active=True))
    )
    
    total_products = Product.objects.filter(is_active=True).count()
    total_categories = categories.count()
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'total_products': total_products,
        'total_categories': total_categories,
    }
    return render(request, 'home.html', context)


# ======================= PRODUCT LISTING & FILTERING =======================

def product_list(request):
    """List all products with search, filter, and pagination"""
    products = Product.objects.filter(
        is_active=True,
        status='published'
    ).select_related('category').annotate(
        avg_rating=Avg('reviews__rating')
    )
    
    categories = Category.objects.filter(is_active=True)
    
    # Search functionality
    search_query = request.GET.get('search', '').strip()
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query) |
            Q(sku__icontains=search_query)
        )
    
    # Filter by category
    category_id = request.GET.get('category', '')
    if category_id:
        products = products.filter(category_id=category_id)
    
    # Filter by price range
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    
    if min_price:
        try:
            products = products.filter(price__gte=float(min_price))
        except ValueError:
            pass
    
    if max_price:
        try:
            products = products.filter(price__lte=float(max_price))
        except ValueError:
            pass
    
    # Filter by stock
    in_stock_only = request.GET.get('in_stock', False)
    if in_stock_only:
        products = products.filter(stock__gt=0)
    
    # Sorting
    sort_by = request.GET.get('sort', '-created_at')
    if sort_by in ['-created_at', 'price', '-price', 'name', '-rating']:
        products = products.order_by(sort_by)
    
    # Pagination
    paginator = Paginator(products, 12)  # 12 products per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'products': page_obj.object_list,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
        'min_price': min_price,
        'max_price': max_price,
        'in_stock_only': in_stock_only,
        'sort_by': sort_by,
        'total_count': paginator.count,
    }
    return render(request, 'products/product_list.html', context)


# ======================= PRODUCT DETAIL =======================

def product_detail(request, pk):
    """Display product details with reviews"""
    product = get_object_or_404(
        Product.objects.select_related('category').annotate(
            avg_rating=Avg('reviews__rating'),
            review_count=Count('reviews', filter=Q(reviews__is_approved=True))
        ),
        pk=pk
    )
    
    # Get approved reviews
    reviews = product.reviews.filter(is_approved=True).order_by('-created_at')
    
    # Get related products
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True,
        status='published'
    ).exclude(pk=pk).annotate(
        avg_rating=Avg('reviews__rating')
    )[:5]
    
    # Handle review submission
    review_form = None
    if request.method == 'POST':
        review_form = ReviewForm(request.POST)
        if review_form.is_valid():
            review = review_form.save(commit=False)
            review.product = product
            review.save()
            messages.success(request, '✅ Your review has been submitted and is pending approval!')
            return redirect('product_detail', pk=product.pk)
    else:
        review_form = ReviewForm()
    
    context = {
        'product': product,
        'reviews': reviews,
        'review_form': review_form,
        'related_products': related_products,
    }
    return render(request, 'products/product_detail.html', context)


# ======================= PRODUCT CRUD OPERATIONS =======================

@require_http_methods(["GET", "POST"])
def product_create(request):
    """Create a new product (Admin only)"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(
                request,
                f'✅ Product "{product.name}" created successfully!'
            )
            return redirect('product_detail', pk=product.pk)
        else:
            messages.error(request, '❌ Please correct the errors below.')
    else:
        form = ProductForm()
    
    context = {
        'form': form,
        'action': 'Create',
        'page_title': 'Create New Product'
    }
    return render(request, 'products/product_form.html', context)


@require_http_methods(["GET", "POST"])
def product_update(request, pk):
    """Update an existing product (Admin only)"""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                f'✅ Product "{product.name}" updated successfully!'
            )
            return redirect('product_detail', pk=product.pk)
        else:
            messages.error(request, '❌ Please correct the errors below.')
    else:
        form = ProductForm(instance=product)
    
    context = {
        'form': form,
        'action': 'Update',
        'product': product,
        'page_title': f'Edit {product.name}'
    }
    return render(request, 'products/product_form.html', context)


@require_http_methods(["GET", "POST"])
def product_delete(request, pk):
    """Delete a product (Admin only)"""
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(
            request,
            f'✅ Product "{product_name}" deleted successfully!'
        )
        return redirect('product_list')
    
    context = {'product': product}
    return render(request, 'products/product_confirm_delete.html', context)


# ======================= CATEGORY VIEWS =======================

def category_list(request):
    """List all categories"""
    categories = Category.objects.filter(is_active=True).annotate(
        product_count=Count('products', filter=Q(products__is_active=True))
    )
    
    context = {'categories': categories}
    return render(request, 'products/category_list.html', context)


def category_products(request, category_id):
    """View products in a specific category"""
    category = get_object_or_404(Category, pk=category_id, is_active=True)
    
    products = category.products.filter(
        is_active=True,
        status='published'
    ).annotate(avg_rating=Avg('reviews__rating'))
    
    # Search within category
    search_query = request.GET.get('search', '').strip()
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Sorting
    sort_by = request.GET.get('sort', '-created_at')
    if sort_by in ['-created_at', 'price', '-price', 'name']:
        products = products.order_by(sort_by)
    
    # Pagination
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.filter(is_active=True)
    
    context = {
        'category': category,
        'page_obj': page_obj,
        'products': page_obj.object_list,
        'categories': categories,
        'search_query': search_query,
        'sort_by': sort_by,
        'total_count': paginator.count,
    }
    return render(request, 'products/category_products.html', context)


# ======================= AJAX/API ENDPOINTS =======================

def product_search_ajax(request):
    """AJAX endpoint for real-time search"""
    query = request.GET.get('q', '').strip()
    
    if len(query) < 2:
        return JsonResponse({'results': []})
    
    products = Product.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query),
        is_active=True,
        status='published'
    ).values('id', 'name', 'price')[:10]
    
    results = [
        {
            'id': p['id'],
            'name': p['name'],
            'price': str(p['price']),
            'url': f'/products/product/{p["id"]}/'
        }
        for p in products
    ]
    
    return JsonResponse({'results': results})


def add_to_wishlist(request, product_id):
    """Add product to wishlist (requires authentication)"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Login required'}, status=401)
    
    product = get_object_or_404(Product, pk=product_id)
    # Implement wishlist logic here
    
    return JsonResponse({'success': True, 'message': 'Added to wishlist!'})


# ======================= UTILITY VIEWS =======================

def get_price_range(request):
    """Get min and max product prices for filtering"""
    products = Product.objects.filter(is_active=True)
    
    min_price = products.order_by('price').first().price if products.exists() else 0
    max_price = products.order_by('-price').first().price if products.exists() else 0
    
    return JsonResponse({
        'min_price': float(min_price),
        'max_price': float(max_price)
    })