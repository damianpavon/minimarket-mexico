from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('products/', views.product_list_view, name='product_list'),
    path('products/<int:pk>/', views.product_detail_view, name='product_detail'),
    path('categories/', views.category_list_view, name='category_list'),
    path('categories/<int:pk>/', views.category_detail_view, name='category_products'),
    path('brands/', views.brand_list_view, name='brand_list'),
    path('brands/<int:pk>/', views.brand_detail_view, name='brand_detail'),
    path('search/', views.search_view, name='search'),
]
