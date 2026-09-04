**# ShopEase 🛒**



**ShopEase is a web-based e-commerce application developed using \*\*Django\*\*. It provides separate modules for customers and administrators to manage the complete online shopping workflow.**



**## 📌 About the Project**



**ShopEase allows customers to register, log in, browse products, search and filter products by category, view product details, manage their shopping cart, place orders, make payments, and track their orders.**



**The application also provides an administrator module for managing product categories, products, customers, orders, and sales reports.**



**This project was developed to gain practical experience with Django concepts such as \*\*Models, Forms, Views, Templates, CRUD operations, Sessions, Database Operations, Authentication, and Role-Based Access\*\*.**



**---**



**## ✨ Features**



**### 👤 Customer Module**



**\* Customer Registration**

**\* Customer Login**

**\* Session-based authentication**

**\* Product browsing**

**\* Product search**

**\* Product category filtering**

**\* Product details**

**\* Add products to cart**

**\* Update cart quantity**

**\* Remove products from cart**

**\* Checkout**

**\* Address and phone number collection**

**\* Multiple payment method selection**

**\* Cash on Delivery option**

**\* Payment status simulation**

**\* Order placement**

**\* View order history**

**\* Track order status**

**\* Customer logout**



**### 🔐 Admin Module**



**\* Separate Admin Login**

**\* Session-based admin authentication**

**\* Admin Dashboard**

**\* Category Management**



&#x20; **\* Add category**

&#x20; **\* View categories**

&#x20; **\* Update category**

&#x20; **\* Delete category**

**\* Product Management**



&#x20; **\* Add product**

&#x20; **\* View products**

&#x20; **\* Search products**

&#x20; **\* Filter products by category**

&#x20; **\* Update product**

&#x20; **\* Delete product**

**\* Customer Management**



&#x20; **\* View customers**

&#x20; **\* Block customers**

&#x20; **\* Unblock customers**

**\* Order Management**



&#x20; **\* View orders**

&#x20; **\* Update order status**

&#x20; **\* Pending**

&#x20; **\* Shipped**

&#x20; **\* Delivered**

&#x20; **\* Cancelled**

**\* Sales Reports**



&#x20; **\* Total sales**

&#x20; **\* Total orders**

&#x20; **\* Top-selling products**

**\* Admin Logout**

**\* Protected admin pages using sessions**



**---**



**## 🛠️ Technologies Used**



**### Backend**



**\* Python**

**\* Django**



**### Frontend**



**\* HTML5**

**\* CSS3**

**\* Django Templates**



**### Database**



**\* SQLite**



**### Development Tools**



**\* Visual Studio Code**

**\* Git**

**\* GitHub**



**---**



**## 🏗️ Project Architecture**



**```text**

&#x20;                   **ShopEase**

&#x20;                      **|**

&#x20;            **+---------+---------+**

&#x20;            **|                   |**

&#x20;       **Customer Module     Admin Module**

&#x20;            **|                   |**

&#x20;    **+-------+-------+     +-----+------+**

&#x20;    **|       |       |     |            |**

&#x20;  **Login   Products  Cart  Categories Products**

&#x20;    **|       |       |     |            |**

&#x20;  **Orders  Search   Checkout Users     Orders**

&#x20;    **|       |       |     |            |**

&#x20;  **Payment Filter   Payment Reports    Status**

&#x20;    **|**

&#x20; **Tracking**

&#x20;                      **|**

&#x20;                   **Django**

&#x20;                      **|**

&#x20;                 **SQLite Database**

**```**



**---**



**## 📂 Project Structure**



**```text**

**project1/**

**│**

**├── manage.py**

**├── README.md**

**├── .gitignore**

**│**

**├── myapp1/**

**│   ├── \_\_init\_\_.py**

**│   ├── admin.py**

**│   ├── apps.py**

**│   ├── forms.py**

**│   ├── models.py**

**│   ├── tests.py**

**│   ├── views.py**

**│   │**

**│   └── migrations/**

**│       ├── \_\_init\_\_.py**

**│       ├── 0001\_initial.py**

**│       ├── 0002\_...**

**│       ├── 0003\_...**

**│       └── 0004\_...**

**│**

**└── project1/**

&#x20;   **├── \_\_init\_\_.py**

&#x20;   **├── asgi.py**

&#x20;   **├── settings.py**

&#x20;   **├── urls.py**

&#x20;   **├── wsgi.py**

&#x20;   **│**

&#x20;   **└── templates/**

&#x20;       **├── add\_category.html**

&#x20;       **├── add\_product.html**

&#x20;       **├── admin\_dashboard.html**

&#x20;       **├── admin\_login.html**

&#x20;       **├── admin\_product\_list.html**

&#x20;       **├── cart.html**

&#x20;       **├── category\_list.html**

&#x20;       **├── checkout.html**

&#x20;       **├── home.html**

&#x20;       **├── login.html**

&#x20;       **├── my\_orders.html**

&#x20;       **├── order\_list.html**

&#x20;       **├── order\_success.html**

&#x20;       **├── payment.html**

&#x20;       **├── payment\_success.html**

&#x20;       **├── product\_detail.html**

&#x20;       **├── product\_list.html**

&#x20;       **├── registration.html**

&#x20;       **├── report.html**

&#x20;       **├── track\_order.html**

&#x20;       **├── update\_cart\_item.html**

&#x20;       **├── update\_category.html**

&#x20;       **├── update\_order\_status.html**

&#x20;       **├── update\_product.html**

&#x20;       **└── user\_list.html**

**```**



**---**



**## 🗄️ Database Models**



**The project currently contains the following Django models:**



**### User**



**Stores customer and administrator information.**



**\* Name**

**\* Email**

**\* Password**

**\* Role**

**\* Block status**



**### Category**



**Stores product categories.**



**### Product**



**Stores product information such as:**



**\* Name**

**\* Price**

**\* Description**

**\* Category**



**### Cart**



**Stores the cart associated with a customer.**



**### CartItem**



**Stores products and quantities inside a customer's cart.**



**### Order**



**Stores:**



**\* Customer**

**\* Total amount**

**\* Order status**

**\* Address**

**\* Phone number**

**\* Payment method**



**### OrderItem**



**Stores products and quantities belonging to an order.**



**### Payment**



**Stores:**



**\* Order**

**\* Amount**

**\* Payment method**

**\* Payment status**



**---**



**## 🔄 Customer Workflow**



**```text**

**Registration**

&#x20;    **↓**

**Login**

&#x20;    **↓**

**Product List**

&#x20;    **↓**

**Search / Category Filter**

&#x20;    **↓**

**Product Details**

&#x20;    **↓**

**Add to Cart**

&#x20;    **↓**

**View Cart**

&#x20;    **↓**

**Update / Remove Cart Items**

&#x20;    **↓**

**Checkout**

&#x20;    **↓**

**Select Payment Method**

&#x20;    **↓**

**Payment**

&#x20;    **↓**

**Order Placed**

&#x20;    **↓**

**My Orders**

&#x20;    **↓**

**Track Order**

**```**



**---**



**## 🔄 Admin Workflow**



**```text**

**Admin Login**

&#x20;    **↓**

**Admin Dashboard**

&#x20;    **↓**

**+-----------------------------+**

**|                             |**

**Categories   Products   Users**

**|             |          |**

**CRUD          CRUD       Block/Unblock**

**|**

**+-----------------------------+**

&#x20;            **↓**

&#x20;          **Orders**

&#x20;            **↓**

&#x20;     **Update Order Status**

&#x20;            **↓**

&#x20;          **Reports**

**```**



**---**



**## 💳 Payment**



**The current version contains a \*\*payment simulation\*\* for development and demonstration purposes.**



**Supported payment methods include:**



**\* UPI**

**\* PhonePe**

**\* Google Pay**

**\* Paytm**

**\* Cash on Delivery**



**For online payment methods, the current implementation marks the simulated payment as completed.**



**For Cash on Delivery, the payment remains pending.**



**> \*\*Note:\*\* A real Razorpay or Stripe payment gateway has not been integrated in the current version.**



**---**



**## 🔒 Security and Access Control**



**The application uses session-based authentication to protect customer and administrator pages.**



**### Customer**



**Customers must log in before accessing protected customer functionality.**



**### Admin**



**Administrators have a separate login and admin session.**



**Admin pages verify the logged-in administrator before allowing access to administrative operations.**



**Customers and administrators have separate roles:**



**```text**

**customer**

**admin**

**```**



**Customers can also be blocked or unblocked by administrators.**



**---**



**## 🚀 How to Run the Project**



**### 1. Clone the Repository**



**```bash**

**git clone https://github.com/ShaikSabeya28/ShopEase.git**

**```**



**### 2. Open the Project**



**```bash**

**cd ShopEase**

**```**



**### 3. Create a Virtual Environment**



**```bash**

**python -m venv venv**

**```**



**### 4. Activate the Virtual Environment**



**For Windows:**



**```bash**

**venv\\Scripts\\activate**

**```**



**### 5. Install Django**



**```bash**

**pip install django**

**```**



**### 6. Apply Migrations**



**```bash**

**python manage.py migrate**

**```**



**### 7. Start the Development Server**



**```bash**

**python manage.py runserver**

**```**



**### 8. Open the Application**



**Open the URL shown in the terminal, usually:**



**```text**

**http://127.0.0.1:8000/**

**```**



**---**



**## 🧪 Current Project Status**



**| Module                | Status      |**

**| --------------------- | ----------- |**

**| Customer Registration | ✅ Completed |**

**| Customer Login        | ✅ Completed |**

**| Product Browsing      | ✅ Completed |**

**| Product Search        | ✅ Completed |**

**| Category Filtering    | ✅ Completed |**

**| Product Details       | ✅ Completed |**

**| Shopping Cart         | ✅ Completed |**

**| Checkout              | ✅ Completed |**

**| Payment Simulation    | ✅ Completed |**

**| Orders                | ✅ Completed |**

**| Order Tracking        | ✅ Completed |**

**| Admin Login           | ✅ Completed |**

**| Admin Dashboard       | ✅ Completed |**

**| Category Management   | ✅ Completed |**

**| Product Management    | ✅ Completed |**

**| User Management       | ✅ Completed |**

**| Order Management      | ✅ Completed |**

**| Reports               | ✅ Completed |**

**| Session Protection    | ✅ Completed |**



**---**



**## 🔮 Future Enhancements**



**The following features can be added in future versions:**



**\* React.js frontend**

**\* FastAPI-based APIs**

**\* REST API integration**

**\* JWT authentication**

**\* PostgreSQL database**

**\* Real Razorpay or Stripe payment integration**

**\* Product images**

**\* Product ratings and reviews**

**\* Wishlist**

**\* Product stock management**

**\* Advanced sales analytics**

**\* Email notifications**

**\* Order cancellation**

**\* Password reset**

**\* Improved security and password hashing**



**---**



**## 👩‍💻 Developer**



**\*\*Shaik Sabeya\*\***



**B.Tech – Information Technology**



**GitHub: \[ShaikSabeya28](https://github.com/ShaikSabeya28)**



**---**



**## 📄 License**



**This project was developed for educational and portfolio purposes.**



