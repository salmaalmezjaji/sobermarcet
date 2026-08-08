# Super Market Management System

A Django-based supermarket storefront and management system with dynamic products, categories, offers, and authentication.

## Project overview

This project includes:
- A dynamic homepage with featured products, latest arrivals, category previews, and live offers.
- Product list and detail pages.
- Category browsing and category-specific product listings.
- User registration, login, and logout using Django authentication.
- Admin registration for categories and products.
- Media handling for product and category images.
- Static assets organized under `static/` and served during development.

## Requirements

- Python 3.12
- Django 6.1
- Pillow

## Setup

1. Create and activate the virtual environment:
   - Windows PowerShell: `python -m venv venv; .\\venv\\Scripts\\Activate.ps1`

2. Install dependencies:
   - `pip install -r requirements.txt`

3. Apply migrations:
   - `python manage.py migrate`

4. Create a superuser for admin access:
   - `python manage.py createsuperuser`

5. Run the development server:
   - `python manage.py runserver`

6. Open the app:
   - http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Notes

- Media uploads are stored in the `media/` directory.
- Static files are served from the `static/` directory during development.
- Add new categories and products through the Django admin to expand the store.
