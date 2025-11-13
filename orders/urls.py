from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('', views.order_list_view, name='order_list'),
    path('<int:pk>/', views.order_detail_view, name='order_detail'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('create/', views.create_order_view, name='create_order'),
    path('<int:pk>/status/', views.UpdateOrderStatusView.as_view(), name='update_status'),
]
