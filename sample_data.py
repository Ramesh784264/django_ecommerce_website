"""
Sample data script for testing the e-commerce site
Run this in Django shell: python manage.py shell < sample_data.py
"""

from django.contrib.auth.models import User
from shop.models import Category, Product

# Create sample categories
categories_data = [
    {'name': 'Electronics', 'slug': 'electronics', 'description': 'Electronic devices and gadgets'},
    {'name': 'Clothing', 'slug': 'clothing', 'description': 'Fashion and apparel'},
    {'name': 'Books', 'slug': 'books', 'description': 'Books and literature'},
    {'name': 'Home & Garden', 'slug': 'home-garden', 'description': 'Home and garden products'},
    {'name': 'Sports', 'slug': 'sports', 'description': 'Sports and fitness equipment'},
]

print("Creating categories...")
for cat_data in categories_data:
    category, created = Category.objects.get_or_create(**cat_data)
    if created:
        print(f"  Created: {category.name}")

# Create sample products
electronics = Category.objects.get(slug='electronics')
clothing = Category.objects.get(slug='clothing')
books = Category.objects.get(slug='books')
home = Category.objects.get(slug='home-garden')
sports = Category.objects.get(slug='sports')

products_data = [
    {
        'category': electronics,
        'name': 'Wireless Headphones',
        'slug': 'wireless-headphones',
        'description': 'High-quality wireless headphones with noise cancellation and long battery life.',
        'price': 199.99,
        'discount_price': 149.99,
        'stock': 50,
        'available': True
    },
    {
        'category': electronics,
        'name': 'Smart Watch',
        'slug': 'smart-watch',
        'description': 'Feature-rich smartwatch with fitness tracking and notifications.',
        'price': 299.99,
        'stock': 30,
        'available': True
    },
    {
        'category': electronics,
        'name': 'Bluetooth Speaker',
        'slug': 'bluetooth-speaker',
        'description': 'Portable Bluetooth speaker with 360-degree sound and waterproof design.',
        'price': 79.99,
        'discount_price': 59.99,
        'stock': 100,
        'available': True
    },
    {
        'category': clothing,
        'name': 'Cotton T-Shirt',
        'slug': 'cotton-tshirt',
        'description': 'Comfortable 100% cotton t-shirt available in multiple colors.',
        'price': 24.99,
        'discount_price': 19.99,
        'stock': 200,
        'available': True
    },
    {
        'category': clothing,
        'name': 'Denim Jeans',
        'slug': 'denim-jeans',
        'description': 'Classic denim jeans with modern fit and premium quality.',
        'price': 79.99,
        'stock': 75,
        'available': True
    },
    {
        'category': clothing,
        'name': 'Winter Jacket',
        'slug': 'winter-jacket',
        'description': 'Warm and stylish winter jacket with waterproof exterior.',
        'price': 149.99,
        'discount_price': 119.99,
        'stock': 40,
        'available': True
    },
    {
        'category': books,
        'name': 'Python Programming Guide',
        'slug': 'python-programming-guide',
        'description': 'Comprehensive guide to Python programming for beginners and experts.',
        'price': 49.99,
        'stock': 150,
        'available': True
    },
    {
        'category': books,
        'name': 'Web Development Essentials',
        'slug': 'web-development-essentials',
        'description': 'Learn modern web development with HTML, CSS, and JavaScript.',
        'price': 39.99,
        'discount_price': 29.99,
        'stock': 120,
        'available': True
    },
    {
        'category': home,
        'name': 'Coffee Maker',
        'slug': 'coffee-maker',
        'description': 'Programmable coffee maker with thermal carafe and auto-shutoff.',
        'price': 89.99,
        'stock': 60,
        'available': True
    },
    {
        'category': home,
        'name': 'Blender',
        'slug': 'blender',
        'description': 'High-powered blender perfect for smoothies and food processing.',
        'price': 69.99,
        'discount_price': 54.99,
        'stock': 80,
        'available': True
    },
    {
        'category': sports,
        'name': 'Yoga Mat',
        'slug': 'yoga-mat',
        'description': 'Non-slip yoga mat with carrying strap and extra thickness.',
        'price': 34.99,
        'discount_price': 24.99,
        'stock': 150,
        'available': True
    },
    {
        'category': sports,
        'name': 'Dumbbells Set',
        'slug': 'dumbbells-set',
        'description': 'Adjustable dumbbells set with storage case.',
        'price': 129.99,
        'stock': 45,
        'available': True
    },
]

print("\nCreating products...")
for prod_data in products_data:
    product, created = Product.objects.get_or_create(
        slug=prod_data['slug'],
        defaults=prod_data
    )
    if created:
        print(f"  Created: {product.name} - ${product.price}")

print("\n" + "="*50)
print("Sample data created successfully!")
print("="*50)
print(f"\nTotal Categories: {Category.objects.count()}")
print(f"Total Products: {Product.objects.count()}")
print("\nYou can now:")
print("1. Browse products at http://127.0.0.1:8000/products/")
print("2. Login to admin at http://127.0.0.1:8000/admin/")
print("3. Add more products through the admin panel")
