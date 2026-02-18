import os
import django
from urllib.request import urlopen, Request
from django.core.files.base import ContentFile
import time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from products.models import Product

# List of products and their image URLs
products_images = {
    'Laptop Pro': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500&h=500&fit=crop',
    'Wireless Mouse': 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=500&h=500&fit=crop',
    'USB-C Cable': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=500&h=500&fit=crop',
    'Mechanical Keyboard': 'https://images.unsplash.com/photo-1587829191301-4b34a11cbac2?w=500&h=500&fit=crop',
    'Wireless Headphones': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&h=500&fit=crop',
    '4K Webcam': 'https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500&h=500&fit=crop',
    'Python Programming': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500&h=500&fit=crop',
    'Django Web Development': 'https://images.unsplash.com/photo-1507842953343-583f20270319?w=500&h=500&fit=crop',
    'JavaScript Essentials': 'https://images.unsplash.com/photo-1495446815901-a7297e01509a?w=500&h=500&fit=crop',
    'React.js Advanced': 'https://images.unsplash.com/photo-1461896836934-ffe607ba8211?w=500&h=500&fit=crop',
    'Data Science Handbook': 'https://images.unsplash.com/photo-1551434494-19fef8cb3f60?w=500&h=500&fit=crop',
    'Web Design Principles': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=500&h=500&fit=crop',
    'Cotton T-Shirt': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=500&h=500&fit=crop',
    'Denim Jeans': 'https://images.unsplash.com/photo-1542272604-787c62d465d1?w=500&h=500&fit=crop',
    'Polo Shirt': 'https://images.unsplash.com/photo-1516687401132-ead894e3e3fe?w=500&h=500&fit=crop',
    'Winter Jacket': 'https://images.unsplash.com/photo-1551028719-00167b16ebc5?w=500&h=500&fit=crop',
    'Jogger Pants': 'https://images.unsplash.com/photo-1552066388-f7d48dc73e9f?w=500&h=500&fit=crop',
    'Casual Sneakers': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500&h=500&fit=crop',
}

print("🖼️  Starting image download and assignment...\n")

success_count = 0
failed_count = 0

for product_name, image_url in products_images.items():
    try:
        # Get the product
        product = Product.objects.get(name=product_name)
        
        # Skip if already has image
        if product.image:
            print(f"⏭️  {product_name} - Already has image, skipping")
            continue
        
        print(f"⬇️  Downloading image for {product_name}...")
        
        # Download image with timeout
        request = Request(image_url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urlopen(request, timeout=10)
        image_data = response.read()
        
        # Save image
        filename = f"{product.slug}.jpg"
        product.image.save(filename, ContentFile(image_data), save=True)
        
        print(f"✅ {product_name} - Image saved successfully!")
        success_count += 1
        
        # Small delay to avoid rate limiting
        time.sleep(1)
        
    except Product.DoesNotExist:
        print(f"⚠️  {product_name} - Product not found in database")
        failed_count += 1
    except Exception as e:
        print(f"❌ {product_name} - Error: {str(e)}")
        failed_count += 1

# Summary
print("\n" + "="*60)
print("✅ IMAGE DOWNLOAD COMPLETE!")
print("="*60)
print(f"✅ Successfully added: {success_count} images")
print(f"❌ Failed: {failed_count} products")
print(f"📦 Total products with images: {Product.objects.filter(image__isnull=False).exclude(image='').count()}")
print(f"📦 Total products: {Product.objects.count()}")