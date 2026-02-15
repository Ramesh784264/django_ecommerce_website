# Django E-Commerce Website

A full-featured e-commerce website built with Django, featuring user authentication, product management, shopping cart, order processing, and more.

## Features

### Core Functionality
- **User Authentication**: User registration, login, and logout
- **Product Management**: Browse products by category, search, and sort
- **Shopping Cart**: Add/remove items, update quantities
- **Checkout Process**: Complete order placement with shipping information
- **Order Management**: View order history and order details
- **Wishlist**: Save favorite products for later
- **Product Reviews**: Rate and review products

### Admin Features
- Full Django admin interface for managing:
  - Categories
  - Products (with stock management)
  - Orders (with status tracking)
  - Reviews
  - User wishlists

### Technical Features
- Session-based shopping cart
- Model relationships (Foreign Keys, Many-to-Many)
- Form validation
- Message framework for user feedback
- Responsive Bootstrap 5 design
- Font Awesome icons
- Custom context processors

## Project Structure

```
ecommerce_project/
├── manage.py                 # Django management script
├── settings.py              # Project settings
├── urls.py                  # Main URL configuration
├── wsgi.py                  # WSGI configuration
├── requirements.txt         # Python dependencies
├── shop/                    # Main application
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── forms.py            # Form classes
│   ├── urls.py             # App URL patterns
│   ├── admin.py            # Admin configuration
│   ├── cart.py             # Shopping cart class
│   ├── context_processors.py
│   └── migrations/         # Database migrations
├── templates/              # HTML templates
│   ├── base.html          # Base template
│   └── shop/              # Shop templates
│       ├── home.html
│       ├── product_list.html
│       ├── product_detail.html
│       ├── cart_detail.html
│       ├── checkout.html
│       ├── order_detail.html
│       ├── order_history.html
│       ├── login.html
│       ├── register.html
│       └── wishlist.html
└── static/                 # Static files (CSS, JS, images)
```

## Models

### Category
- Product categories with name, slug, and description

### Product
- Product information including:
  - Name, slug, description
  - Price and optional discount price
  - Stock quantity
  - Category relationship
  - Image upload
  - Availability status

### Order
- Customer order information:
  - User relationship
  - Shipping details (name, address, phone, etc.)
  - Order status (pending, processing, shipped, delivered, cancelled)
  - Total amount
  - Payment status

### OrderItem
- Individual items in an order
- Links products to orders with quantity and price

### Review
- Product reviews with rating (1-5 stars) and comment
- One review per user per product

### Wishlist
- User's saved products for future purchase

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Create Database Tables
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### Step 4: Run Development Server
```bash
python manage.py runserver
```

The website will be available at: http://127.0.0.1:8000/

Admin panel: http://127.0.0.1:8000/admin/

## Usage Guide

### For Users

1. **Browse Products**
   - Visit the homepage to see featured products
   - Click "Products" to view all products
   - Use search and filters to find specific items

2. **Shopping Cart**
   - Click "Add to Cart" on any product
   - View cart by clicking the cart icon in navigation
   - Update quantities or remove items

3. **Checkout**
   - Must be logged in to checkout
   - Fill in shipping information
   - Review order and place

4. **Account Management**
   - Register for a new account
   - Login to access wishlist and order history
   - View past orders and their status

### For Administrators

1. **Login to Admin Panel**
   - Navigate to `/admin/`
   - Use superuser credentials

2. **Add Categories**
   - Go to Categories section
   - Add new categories with name and slug

3. **Add Products**
   - Go to Products section
   - Fill in product details:
     - Name, description, price
     - Category, stock quantity
     - Upload product image
     - Set availability

4. **Manage Orders**
   - View all customer orders
   - Update order status
   - Mark orders as paid

5. **Monitor Reviews**
   - View all product reviews
   - Remove inappropriate content if needed

## Key Views and URLs

| URL Pattern | View | Description |
|------------|------|-------------|
| `/` | home | Homepage with featured products |
| `/products/` | product_list | All products |
| `/products/category/<slug>/` | product_list_by_category | Category products |
| `/product/<slug>/` | product_detail | Product details |
| `/cart/` | cart_detail | Shopping cart |
| `/cart/add/<id>/` | cart_add | Add to cart |
| `/cart/remove/<id>/` | cart_remove | Remove from cart |
| `/checkout/` | checkout | Checkout page |
| `/order/<id>/` | order_detail | Order confirmation |
| `/orders/` | order_history | User's orders |
| `/register/` | register | User registration |
| `/login/` | user_login | User login |
| `/logout/` | user_logout | User logout |
| `/wishlist/` | wishlist_view | User's wishlist |

## Shopping Cart Implementation

The shopping cart uses Django sessions to store cart data. Key features:

- **Session-based**: Works without requiring login
- **Persistent**: Cart data survives page refreshes
- **CRUD Operations**: Add, update, remove items
- **Total Calculation**: Automatic price totals
- **Context Processor**: Cart count available in all templates

## Forms

1. **UserRegisterForm**: User registration with validation
2. **UserLoginForm**: User authentication
3. **CheckoutForm**: Shipping information for orders
4. **ReviewForm**: Product review submission

## Security Features

- CSRF protection on all forms
- Password validation
- Login required decorators for protected views
- Secure session management
- SQL injection prevention (Django ORM)

## Customization

### Styling
- Edit `templates/base.html` for global styles
- Modify CSS in the `<style>` section or create external CSS files

### Adding New Features
1. Update `models.py` for new database tables
2. Run `makemigrations` and `migrate`
3. Create views in `views.py`
4. Add URL patterns in `urls.py`
5. Create templates in `templates/shop/`
6. Register models in `admin.py` for admin interface

### Email Notifications (Future Enhancement)
To add email notifications:
1. Configure email settings in `settings.py`
2. Use Django's `send_mail()` function
3. Send order confirmation emails

### Payment Integration (Future Enhancement)
To integrate payment gateways:
1. Choose a provider (Stripe, PayPal, etc.)
2. Install required packages
3. Add payment views and templates
4. Update Order model with payment info

## Production Deployment Checklist

Before deploying to production:

1. **Security Settings**
   ```python
   DEBUG = False
   SECRET_KEY = 'generate-new-secret-key'
   ALLOWED_HOSTS = ['yourdomain.com']
   ```

2. **Database**
   - Switch to PostgreSQL or MySQL
   - Update DATABASES setting

3. **Static Files**
   ```bash
   python manage.py collectstatic
   ```

4. **Media Files**
   - Configure media file storage (AWS S3, etc.)

5. **Environment Variables**
   - Use environment variables for sensitive data
   - Never commit secret keys to version control

6. **HTTPS**
   - Enable SSL/TLS
   - Set SECURE_SSL_REDIRECT = True

7. **Email**
   - Configure production email backend

## Testing

To test the application:

```bash
# Run tests
python manage.py test shop

# Create test data in admin panel or Django shell
python manage.py shell
```

## Troubleshooting

### Common Issues

1. **Migration Errors**
   ```bash
   python manage.py makemigrations --empty shop
   python manage.py migrate --fake
   ```

2. **Static Files Not Loading**
   ```bash
   python manage.py collectstatic
   ```

3. **Cart Not Working**
   - Check session middleware is enabled
   - Verify CART_SESSION_ID in settings

4. **Images Not Displaying**
   - Ensure Pillow is installed
   - Check MEDIA_URL and MEDIA_ROOT settings
   - Verify image files exist

## Technologies Used

- **Backend**: Django 4.2
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Icons**: Font Awesome 6
- **Database**: SQLite (development), PostgreSQL/MySQL (production)
- **Image Processing**: Pillow

## Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is for educational purposes.

## Support

For issues or questions:
- Check the Django documentation: https://docs.djangoproject.com/
- Review the code comments
- Test in Django shell for debugging

## Future Enhancements

Possible features to add:
- [ ] Payment gateway integration (Stripe, PayPal)
- [ ] Email notifications for orders
- [ ] Product variations (size, color)
- [ ] Coupon/discount codes
- [ ] Product recommendations
- [ ] Advanced search with filters
- [ ] Guest checkout
- [ ] Multiple product images
- [ ] Product inventory alerts
- [ ] Sales analytics dashboard
- [ ] Customer reviews with images
- [ ] Social media integration
- [ ] Multi-currency support
- [ ] Shipping cost calculation
- [ ] Product comparison feature
