# Lumina Store | Full-Stack eCommerce Application

A modern, responsive eCommerce platform built with a Flask REST API and Vanilla JavaScript.

## Features
- **User Authentication**: JWT-based login and registration with secure password hashing.
- **Product Management**: CRUD operations for products (Admin restricted).
- **Shopping Cart**: Add/remove items, manage quantities, and inventory check.
- **Checkout System**: Place orders and track stock levels.
- **Responsive UI**: Premium glassmorphism design that works on mobile and desktop.

## Folder Structure
```
AMAZON/
├── backend/
│   ├── app.py              # Main entry point
│   ├── auth_routes.py      # Auth endpoints
│   ├── cart_routes.py      # Cart & Checkout endpoints
│   ├── config.py           # Configuration
│   ├── models.py           # Database models
│   ├── product_routes.py   # Product CRUD endpoints
│   └── requirements.txt    # Python dependencies
├── database/
│   └── schema.sql          # SQL Database Schema
└── frontend/
    ├── css/
    │   └── styles.css      # Design system
    ├── js/
    │   ├── api.js          # API utility
    │   └── auth.js         # Session management
    ├── pages/
    │   ├── admin.html      # Admin dashboard
    │   ├── cart.html       # Shopping cart
    │   ├── detail.html     # Product detail
    │   ├── listing.html    # Product catalog
    │   ├── login.html      # Login page
    │   └── register.html   # Signup page
    └── index.html          # Home page
```

## Setup Instructions

### 1. Backend Setup
1. Navigate to the `backend/` directory.
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python app.py
   ```
   The API will start at `http://localhost:5000`.

### 2. Frontend Setup
1. You can serve the `frontend/` directory using any local server (e.g., Live Server in VS Code or `python -m http.server`).
2. Open `index.html` in your browser.

### 3. Usage
- **Admin Access**: To access the admin panel, you can register a user and manually set `is_admin = True` in the `ecommerce.db` (SQLite) or update the registration route to accept an `is_admin` flag for testing.
- **Testing**:
    1. Register an account.
    2. Login.
    3. Go to Admin page and add some products.
    4. Browse the products on the Home or Listing page.
    5. Add items to your cart and checkout.
