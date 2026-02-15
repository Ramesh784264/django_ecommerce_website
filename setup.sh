#!/bin/bash

echo "=========================================="
echo "Django E-Commerce Setup Script"
echo "=========================================="
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "Creating database tables..."
python manage.py makemigrations
python manage.py migrate

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Create a superuser account:"
echo "   python manage.py createsuperuser"
echo ""
echo "2. Run the development server:"
echo "   python manage.py runserver"
echo ""
echo "3. Access the site at:"
echo "   http://127.0.0.1:8000/"
echo ""
echo "4. Access the admin panel at:"
echo "   http://127.0.0.1:8000/admin/"
echo ""
echo "=========================================="
