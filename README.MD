# Mini E-commerce Django Project

## Project Overview

A full-stack mini e-commerce platform built with Django, DRF, and React (frontend templates).  
Features:
- User registration/login with JWT
- Product listing, detail, add/edit/delete (admin & owner)
- Cart management (add/update/remove)
- Place order and view order history
- Admin dashboard for product/order management
- Mock payment flow
- Celery (optional for email notifications)
- Unit tests included

---

## Setup Instructions (Manual)

1. Clone the repository:
   ```bash
   git clone https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git
   cd <REPO_NAME>


Features

JWT authentication (login/signup)

Product listing and CRUD (admin & owner)

Cart management (add/update/remove)

Place orders

Admin management for products & categories

Order history for customers

Download order receipt as PDF

Frontend templates for user/admin

Celery task for email (mock)

Docker support

Unit tests included

API Endpoints
Authentication

POST /api/auth/token/ → Obtain JWT

POST /api/auth/token/refresh/ → Refresh token

Products

GET /api/products/ → List products

GET /api/products/<id>/ → Product detail

POST /api/products/ → Create (owner/admin only)

PATCH /api/products/<id>/ → Update (owner/admin only)

DELETE /api/products/<id>/ → Delete (owner/admin only)

Cart

GET /api/cart/ → View cart

POST /api/cart/ → Add product to cart

PATCH /api/cart/<id>/ → Update quantity

DELETE /api/cart/<id>/ → Remove item

Orders

POST /api/orders/ → Place order

GET /api/orders/ → List user orders

GET /api/orders/<id>/receipt/ → Download PDF receipt

Frontend URLs (Django Templates)

/ → Home

/product/<id>/ → Product detail

/cart/ → Cart page

/checkout/ → Checkout

/orders/success/<id>/ → Order success

/login/ → Login page

/signup/ → Signup page

/dashboard/ → Admin dashboard

/dashboard/products/<id>/edit/ → Edit product page

/orders/receipt/<id>/ → Download receipt PDF (session-authenticated)

Unit Tests

Run all tests:

python manage.py test

Example Tests

catalog/tests.py → Product CRUD and permission tests

orders/tests.py → Cart-to-order flow tests