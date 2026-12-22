from django.urls import path
from django.views.generic import RedirectView
from  myapp1 import views

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='home', permanent=False)),
    path('home/', views.Home, name='home'),

    # =========================
    # CUSTOMER MODULE
    # =========================

    # Registration & Login
    path('register/', views.Registration, name='registration'),
    path('login/', views.Login, name='login'),

    # Products
    path('products/', views.Product_List, name='customer_product_list'),
    path('product/<int:product_id>/', views.Product_Detail, name='product_detail'),

    # Cart
    path('add-to-cart/<int:product_id>/', views.Add_To_Cart, name='add_to_cart'),
    path('cart/', views.View_Cart, name='view_cart'),
    path('update-cart/<int:cart_item_id>/', views.Update_Cart_Item, name='update_cart_item'),
    path('delete-cart/<int:cart_item_id>/', views.Delete_Cart_Item, name='delete_cart_item'),

    # Checkout & Orders
    path('checkout/', views.CheckOut, name='checkout'),
    path('my-orders/', views.My_Orders, name='my_orders'),
    path('track-order/<int:order_id>/', views.Track_Order, name='track_order'),

    # Payment
    path('payment/<int:order_id>/', views.Payment_View, name='payment'),
    

    # =========================
    # ADMIN MODULE
    # =========================

    # Admin Login & Dashboard
    path('admin-login/', views.Admin_Login, name='admin_login'),
    path('admin-dashboard/', views.Admin_Dashboard, name='admin_dashboard'),

    # Categories
    path('add-category/', views.Add_Category, name='add_category'),
    path('categories/', views.Category_List, name='category_list'),
    path('update-category/<int:category_id>/', views.Update_Category, name='update_category'),
    path('delete-category/<int:category_id>/', views.Delete_Category, name='delete_category'),

    # Products
    path('admin-add-product/', views.Admin_Add_Product, name='admin_add_product'),
    path('admin-products/', views.Admin_Product_List, name='product_list'),
    path('admin-update-product/<int:product_id>/', views.Admin_Update_Product, name='admin_update_product'),
    path('admin-delete-product/<int:product_id>/', views.Admin_Delete_Product, name='admin_delete_product'),

    # Users
    path('users/', views.Admin_User_List, name='user_list'),
    path('block-user/<int:user_id>/', views.Block_User, name='block_user'),
    path('unblock-user/<int:user_id>/', views.Unblock_User, name='unblock_user'),

    # Orders
    path('orders/', views.Admin_Order_List, name='order_list'),
    path('update-order-status/<int:order_id>/', views.Admin_Update_Order_Status, name='update_order_status'),

    # Reports
    path('reports/', views.Admin_Report, name='admin_report'),

    # Logout
    path('logout/', views.Logout, name='logout'),

    # Admin Logout
    path('admin-logout/', views.Admin_Logout, name='admin_logout'),
]