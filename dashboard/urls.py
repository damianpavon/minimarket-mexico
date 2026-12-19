from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('reports/', views.reports_view, name='reports'),
    path('reports/sales/', views.sales_report_view, name='sales_report'),
    path('reports/inventory/', views.inventory_report_view, name='inventory_report'),
    path('reports/customers/', views.customers_report_view, name='customers_report'),
    path('orders/', views.orders_view, name='orders'),
    path('stock/', views.stock_view, name='stock'),
    # Product management URLs
    path('products/', views.product_list_view, name='product_list'),
    path('products/add/', views.product_add_view, name='product_add'),
    path('products/<int:pk>/edit/', views.product_edit_view, name='product_edit'),
    path('products/<int:pk>/delete/', views.product_delete_view, name='product_delete'),
    # Category management URLs
    path('categories/', views.category_list_view, name='category_list'),
    path('categories/add/', views.category_add_view, name='category_add'),
    path('categories/<int:pk>/edit/', views.category_edit_view, name='category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete_view, name='category_delete'),
]
