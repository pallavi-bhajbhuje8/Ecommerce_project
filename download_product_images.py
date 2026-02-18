import os
import django
from urllib.request import urlopen
from django.core.files.base import ContentFile
import time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from products.models import Category, Product
from decimal import Decimal

# Get or create categories
electronics, _ = Category.objects.get_or_create(name="Electronics", defaults={'description': 'Electronic devices and gadgets'})
books, _ = Category.objects.get_or_create(name="Books", defaults={'description': 'Digital and printed books'})
clothing, _ = Category.objects.get_or_create(name="Clothing", defaults={'description': 'Apparel and accessories'})

print("✅ Categories ready\n")

# ===== ELECTRONICS PRODUCTS =====
print("📱 Creating Electronics products with images...\n")

electronics_data = [
    {
        'name': 'Laptop Pro',
        'description': 'High-performance laptop with 16GB RAM and 512GB SSD',
        'price': Decimal("1299.99"),
        'discount_price': Decimal("999.99"),
        'stock': 10,
        'sku': 'LAPTOP-PRO-001',
        'image_url': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500&q=80'
    },
    {
        'name': 'Wireless Mouse',
        'description': 'Ergonomic wireless mouse with long battery life',
        'price': Decimal("29.99"),
        'stock': 50,
        'sku': 'MOUSE-001',
        'image_url': 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=500&q=80'
    },
    {
        'name': 'USB-C Cable',
        'description': 'Fast charging USB-C cable (60W)',
        'price': Decimal("12.99"),
        'stock': 100,
        'sku': 'CABLE-USB-C-001',
        'image_url': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=500&q=80'
    },
    {
        'name': 'Mechanical Keyboard',
        'description': 'RGB Mechanical keyboard with Cherry MX switches',
        'price': Decimal("129.99"),
        'discount_price': Decimal("89.99"),
        'stock': 25,
        'sku': 'KEYBOARD-001',
        'image_url': 'https://images.unsplash.com/photo-1587829191301-4b34a11cbac2?w=500&q=80'
    },
    {
        'name': 'Wireless Headphones',
        'description': 'Premium wireless headphones with noise cancellation',
        'price': Decimal("199.99"),
        'discount_price': Decimal("149.99"),
        'stock': 15,
        'sku': 'HEADPHONES-001',
        'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80'
    },
    {
        'name': '4K Webcam',
        'description': '4K Ultra HD webcam with auto-focus',
        'price': Decimal("79.99"),
        'stock': 30,
        'sku': 'WEBCAM-001',
        'image_url': 'https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500&q=80'
    }
]

for prod in electronics_data:
    image_url = prod.pop('image_url')
    product, created = Product.objects.get_or_create(
        name=prod['name'],
        defaults={**prod, 'category': electronics, 'is_active': True, 'status': 'published'}
    )
    
    if image_url:
        try:
            print(f"⬇️  Downloading image for {product.name}...")
            response = urlopen(image_url, timeout=10)
            image_data = response.read()
            filename = f"{product.slug}.jpg"
            product.image.save(filename, ContentFile(image_data), save=True)
            print(f"✅ {product.name} - Image saved successfully\n")
            time.sleep(0.5)  # Small delay between downloads
        except Exception as e:
            print(f"⚠️  {product.name} - Error: {str(e)}\n")

# ===== BOOKS PRODUCTS =====
print("\n📚 Creating Books products with images...\n")

books_data = [
    {
        'name': 'Python Programming',
        'description': 'Complete guide to Python programming',
        'price': Decimal("39.99"),
        'discount_price': Decimal("29.99"),
        'stock': 50,
        'sku': 'BOOK-PYTHON-001',
        'image_url': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500&q=80'
    },
    {
        'name': 'Django Web Development',
        'description': 'Master Django framework',
        'price': Decimal("44.99"),
        'discount_price': Decimal("34.99"),
        'stock': 40,
        'sku': 'BOOK-DJANGO-001',
        'image_url': 'https://images.unsplash.com/photo-1507842953343-583f20270319?w=500&q=80'
    },
    {
        'name': 'JavaScript Essentials',
        'description': 'Complete JavaScript guide',
        'price': Decimal("34.99"),
        'discount_price': Decimal("24.99"),
        'stock': 35,
        'sku': 'BOOK-JS-001',
        'image_url': 'https://images.unsplash.com/photo-1495446815901-a7297e01509a?w=500&q=80'
    },
    {
        'name': 'React.js Advanced',
        'description': 'Advanced React patterns',
        'price': Decimal("49.99"),
        'discount_price': Decimal("39.99"),
        'stock': 30,
        'sku': 'BOOK-REACT-001',
        'image_url': 'https://images.unsplash.com/photo-1461896836934-ffe607ba8211?w=500&q=80'
    },
    {
        'name': 'Data Science Handbook',
        'description': 'Comprehensive guide to data science',
        'price': Decimal("59.99"),
        'discount_price': Decimal("44.99"),
        'stock': 25,
        'sku': 'BOOK-DS-001',
        'image_url': 'https://images.unsplash.com/photo-1551434494-19fef8cb3f60?w=500&q=80'
    },
    {
        'name': 'Web Design Principles',
        'description': 'Learn modern web design',
        'price': Decimal("44.99"),
        'discount_price': Decimal("34.99"),
        'stock': 20,
        'sku': 'BOOK-DESIGN-001',
        'image_url': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=500&q=80'
    }
]

for prod in books_data:
    image_url = prod.pop('image_url')
    product, created = Product.objects.get_or_create(
        name=prod['name'],
        defaults={**prod, 'category': books, 'is_active': True, 'status': 'published'}
    )
    
    if image_url:
        try:
            print(f"⬇️  Downloading image for {product.name}...")
            response = urlopen(image_url, timeout=10)
            image_data = response.read()
            filename = f"{product.slug}.jpg"
            product.image.save(filename, ContentFile(image_data), save=True)
            print(f"✅ {product.name} - Image saved successfully\n")
            time.sleep(0.5)
        except Exception as e:
            print(f"⚠️  {product.name} - Error: {str(e)}\n")

# ===== CLOTHING PRODUCTS =====
print("\n👕 Creating Clothing products with images...\n")

clothing_data = [
    {
        'name': 'Cotton T-Shirt',
        'description': '100% cotton t-shirt in multiple colors',
        'price': Decimal("19.99"),
        'discount_price': Decimal("14.99"),
        'stock': 100,
        'sku': 'SHIRT-COTTON-001',
        'image_url': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=500&q=80'
    },
    {
        'name': 'Denim Jeans',
        'description': 'Classic blue denim jeans',
        'price': Decimal("59.99"),
        'discount_price': Decimal("49.99"),
        'stock': 60,
        'sku': 'JEANS-001',
        'image_url': 'https://images.unsplash.com/photo-1542272604-787c62d465d1?w=500&q=80'
    },
    {
        'name': 'Polo Shirt',
        'description': 'Premium polo shirt',
        'price': Decimal("44.99"),
        'discount_price': Decimal("34.99"),
        'stock': 45,
        'sku': 'SHIRT-POLO-001',
        'image_url': 'https://images.unsplash.com/photo-1516687401132-ead894e3e3fe?w=500&q=80'
    },
    {
        'name': 'Winter Jacket',
        'description': 'Warm winter jacket',
        'price': Decimal("129.99"),
        'discount_price': Decimal("79.99"),
        'stock': 20,
        'sku': 'JACKET-001',
        'image_url': 'https://images.unsplash.com/photo-1551028719-00167b16ebc5?w=500&q=80'
    },
    {
        'name': 'Jogger Pants',
        'description': 'Comfortable jogger pants',
        'price': Decimal("39.99"),
        'discount_price': Decimal("29.99"),
        'stock': 50,
        'sku': 'PANTS-JOGGER-001',
        'image_url': 'https://images.unsplash.com/photo-1552066388-f7d48dc73e9f?w=500&q=80'
    },
    {
        'name': 'Casual Sneakers',
        'description': 'Stylish casual sneakers',
        'price': Decimal("79.99"),
        'discount_price': Decimal("59.99"),
        'stock': 40,
        'sku': 'SHOES-SNEAKER-001',
        'image_url': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500&q=80'
    }
]

for prod in clothing_data:
    image_url = prod.pop('image_url')
    product, created = Product.objects.get_or_create(
        name=prod['name'],
        defaults={**prod, 'category': clothing, 'is_active': True, 'status': 'published'}
    )
    
    if image_url:
        try:
            print(f"⬇️  Downloading image for {product.name}...")
            response = urlopen(image_url, timeout=10)
            image_data = response.read()
            filename = f"{product.slug}.jpg"
            product.image.save(filename, ContentFile(image_data), save=True)
            print(f"✅ {product.name} - Image saved successfully\n")
            time.sleep(0.5)
        except Exception as e:
            print(f"⚠️  {product.name} - Error: {str(e)}\n")

# Verify
print("\n" + "="*60)
print("✅ PRODUCTS WITH IMAGES CREATED SUCCESSFULLY!")
print("="*60)
print(f"📦 Total Products: {Product.objects.count()}")
print(f"📸 Products with images: {Product.objects.filter(image__isnull=False).exclude(image='').count()}")
print("\n📂 Products by Category:")
for cat in Category.objects.all():
    count = cat.products.count()
    print(f"  ✅ {cat.name}: {count} products")