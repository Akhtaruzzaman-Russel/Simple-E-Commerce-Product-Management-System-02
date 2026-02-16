from django.urls import path
from . import views

urlpatterns = [

    path('register/', views.registerPage, name='registerPage'),
    path('login/', views.loginPage, name='loginPage'),
    path('Logout/', views.Logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Category
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.create_category, name='create_category'),

    # Seller Products
    path('seller/products/', views.seller_products, name='seller_products'),
    path('seller/products/add/', views.create_product, name='create_product'),
    path('seller/products/edit/<int:product_id>/', views.edit_product, name='edit_product'),
    path('seller/products/delete/<int:product_id>/', views.delete_product, name='delete_product'),

    # Customer Products
    path('products/', views.product_list, name='product_list'),

    # Orders
    path('orders/place/<int:product_id>/', views.place_order, name='place_order'),
    path('orders/my/', views.my_orders, name='my_orders'),

    # Seller Order Management
    path('seller/orders/', views.product_orders, name='product_orders'),
    path('seller/orders/status/<int:order_id>/', views.change_order_status, name='change_order_status'),
]
