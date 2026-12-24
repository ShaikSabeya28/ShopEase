# 🛒 ShopEase – E-Commerce Website

A web-based **e-commerce application** developed using **Python, Django, HTML, CSS, and SQLite**. ShopEase provides separate **Customer and Admin modules** for managing products, shopping carts, orders, payments, users, and sales reports.


## 🚀 Live Demo

**Live Demo: coming soon — link to be added after deployment**

The demo is prepared for Render's free tier (see `render.yaml`). The free
instance sleeps when idle, so the first visit may take about a minute to
wake up. Demo data is re-seeded on every startup and **resets whenever the
service restarts** — anything you add, order, or change in the demo is
temporary. Payments are simulated; no real payment is processed. Please do
not enter real personal or payment information into the demo.

### Demo accounts (demo-only)

| Role | Email | Password | Start page |
| --- | --- | --- | --- |
| Customer | `demo@shopease.example` | `demo12345` | `/login/` |
| Admin | `admin@shopease.example` | `admin12345` | `/admin-login/` |

These accounts exist only for the public portfolio demo and are recreated
by `python manage.py seed_demo` on startup. You can also register your own
customer account from the registration page.

## 📸 Screenshots

**Customer home** — landing page after customer login.

![ShopEase customer home](docs/screenshots/home.png)

**Product listing** — search and category filtering over the seeded catalogue.

![ShopEase product listing](docs/screenshots/products.png)

**Product detail** — price, description and add-to-cart.

![ShopEase product detail](docs/screenshots/product-detail.png)

**Shopping cart** — quantity updates, remove, and order summary.

![ShopEase shopping cart](docs/screenshots/cart.png)

**Admin dashboard** — separate admin module for categories, products, users, orders and reports.

![ShopEase admin dashboard](docs/screenshots/admin-dashboard.png)

**Mobile home** — responsive layout on a phone-sized viewport.

<img src="docs/screenshots/home-mobile.png" alt="ShopEase mobile home" width="320">

---

## 🌟 Features

### 👤 Customer Module

* 📝 **Customer Registration**

  * Create a new customer account with name, email, and password.

* 🔐 **Customer Login**

  * Secure session-based customer login.

* 🛍️ **Product Browsing**

  * View available products with their name, price, description, and category.

* 🔎 **Product Search**

  * Search products by product name.

* 📂 **Category Filtering**

  * Filter products based on categories.

* 📋 **Product Details**

  * View detailed information about individual products.

* 🛒 **Shopping Cart**

  * Add products to the cart.
  * Update product quantities.
  * Remove products from the cart.

* 💳 **Checkout**

  * Enter delivery address and phone number.
  * Select a payment method.

* 💰 **Payment**

  * Supports UPI, PhonePe, Google Pay, Paytm, and Cash on Delivery.
  * Payment is currently simulated for development purposes.

* 📦 **Order Management**

  * Place orders.
  * View previous orders.
  * Track order status.

* 🚪 **Customer Logout**

  * Securely end the customer session.

---

### 👨‍💼 Admin Module

* 🔐 **Admin Login**

  * Separate login system for administrators.

* 📊 **Admin Dashboard**

  * Central dashboard for managing the e-commerce application.

* 📂 **Category Management**

  * Add categories.
  * View categories.
  * Update categories.
  * Delete categories.

* 📦 **Product Management**

  * Add products.
  * View products.
  * Search products.
  * Filter products by category.
  * Update products.
  * Delete products.

* 👥 **Customer Management**

  * View registered customers.
  * Block customers.
  * Unblock customers.

* 🛒 **Order Management**

  * View customer orders.
  * Update order status.
  * Manage Pending, Shipped, Delivered, and Cancelled orders.

* 📈 **Sales Reports**

  * View total sales.
  * View total orders.
  * View top-selling products.

* 🚪 **Admin Logout**

  * Securely end the administrator session.

---

## 🛠️ Tech Stack

| Technology       | Role                         |
| ---------------- | ---------------------------- |
| **Python**       | Backend Programming          |
| **Django**       | Web Framework                |
| **HTML5**        | Frontend Structure           |
| **CSS3**         | Styling and Design           |
| **SQLite**       | Database                     |
| **Django Forms** | Form Handling and Validation |
| **Git**          | Version Control              |
| **GitHub**       | Source Code Management       |
| **VS Code**      | Development Environment      |
| **Gunicorn**     | Production WSGI Server       |
| **WhiteNoise**   | Static File Serving          |
| **Render**       | Free-Tier Demo Hosting       |

---

## 📂 Project Structure

```text
project1/
│
├── manage.py
├── README.md
├── .gitignore
│
├── myapp1/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── views.py
│   │
│   └── migrations/
│       ├── __init__.py
│       ├── 0001_initial.py
│       ├── 0002_...
│       ├── 0003_...
│       └── 0004_...
│
└── project1/
    ├── __init__.py
    ├── asgi.py
    ├── settings.py
    ├── urls.py
    ├── wsgi.py
    │
    └── templates/
        ├── add_category.html
        ├── add_product.html
        ├── admin_dashboard.html
        ├── admin_login.html
        ├── admin_product_list.html
        ├── cart.html
        ├── category_list.html
        ├── checkout.html
        ├── home.html
        ├── login.html
        ├── my_orders.html
        ├── order_list.html
        ├── order_success.html
        ├── payment.html
        ├── payment_success.html
        ├── product_detail.html
        ├── product_list.html
        ├── registration.html
        ├── report.html
        ├── track_order.html
        ├── update_cart_item.html
        ├── update_category.html
        ├── update_order_status.html
        ├── update_product.html
        └── user_list.html
```

---

## 🗄️ Main Models

The ShopEase application contains the following Django models:

### 👤 User

Stores customer and administrator information.

* Name
* Email
* Password
* Role
* Block Status

### 📂 Category

Stores product categories.

### 📦 Product

Stores product information.

* Product Name
* Price
* Description
* Category

### 🛒 Cart

Stores the shopping cart associated with a customer.

### 🛍️ CartItem

Stores products and their quantities inside the customer's cart.

### 📦 Order

Stores customer order information.

* Customer
* Total Amount
* Order Status
* Address
* Phone Number
* Payment Method

### 📋 OrderItem

Stores products and quantities belonging to an order.

### 💳 Payment

Stores payment information.

* Order
* Amount
* Payment Method
* Payment Status

---

## 🏗️ Application Workflow

### 👤 Customer Workflow

```text
Registration
      ↓
Login
      ↓
Product List
      ↓
Search / Category Filter
      ↓
Product Details
      ↓
Add to Cart
      ↓
View Cart
      ↓
Update / Remove Items
      ↓
Checkout
      ↓
Payment
      ↓
Order Placed
      ↓
My Orders
      ↓
Track Order
```

### 👨‍💼 Admin Workflow

```text
Admin Login
      ↓
Admin Dashboard
      ↓
Categories
      ↓
Products
      ↓
Users
      ↓
Orders
      ↓
Reports
```

---

## 💳 Payment System

The current version includes a **payment simulation** for demonstration purposes.

### Supported Payment Methods

* UPI
* PhonePe
* Google Pay
* Paytm
* Cash on Delivery

For online payment methods, the simulated payment is marked as **Completed**.

For Cash on Delivery, the payment remains **Pending**.

> **Note:** Real Razorpay or Stripe integration has not yet been implemented.

---

## 🔐 Authentication & Access Control

ShopEase uses **session-based authentication**.

### Customer

Customers must log in before accessing protected customer functionality.

### Admin

Administrators have a separate admin login and admin session.

Admin pages are protected so that only authenticated administrators can access administrative functionality.

The application supports two roles:

```text
customer
admin
```

Administrators can also block or unblock customer accounts.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/ShaikSabeya28/ShopEase.git
cd ShopEase
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Migrations and Seed Demo Data

```bash
python manage.py migrate
python manage.py seed_demo
```

`seed_demo` is idempotent (safe to re-run) and creates the demo
categories, products and the demo accounts listed at the top of this
README. Locally, `DEBUG` defaults to `True`; set `DEBUG=false` (and a
real `SECRET_KEY`) to run with production settings.

### 6. Start the Development Server

```bash
python manage.py runserver
```

### 7. Open the Application

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

Log in with the demo customer account above, or register a new account.

### Deploying the demo on Render (free tier)

`render.yaml` is a Render Blueprint for a free Python web service, and
`build.sh` installs dependencies, collects static files, migrates and
seeds. Because the free filesystem is ephemeral, the start command runs
`migrate` and `seed_demo` again before starting Gunicorn, so the demo
catalogue and demo accounts come back after every restart and any visitor
changes are wiped. `SECRET_KEY` is generated by Render
(`generateValue: true`) and `DEBUG=false` is set in the Blueprint.
SQLite is used deliberately for this demo; a production deployment would
use PostgreSQL and persistent storage.

---

## 🔮 Future Enhancements

The following features can be added in future versions:

* ⚛️ React.js frontend
* ⚡ FastAPI integration
* 🔗 REST APIs
* 🔐 JWT Authentication
* 🐘 PostgreSQL database
* 💳 Razorpay payment integration
* 💳 Stripe payment integration
* 🖼️ Product image upload
* ⭐ Product ratings and reviews
* ❤️ Wishlist
* 📦 Product stock management
* 📊 Advanced sales analytics
* 📧 Email notifications
* 🔑 Password reset functionality
* 📱 Improved responsive design

---

---

## 📄 License

This project is developed for **educational and portfolio purposes**.

---

## 🙌 Acknowledgements

* Python
* Django Documentation
* SQLite
* HTML & CSS
* Git & GitHub
* OpenAI ChatGPT

---

## 👩‍💻 Developer

**Shaik Sabeya**

B.Tech – Information Technology

GitHub: [ShaikSabeya28](https://github.com/ShaikSabeya28)

---

⭐ If you find this project useful, consider giving the repository a star!
