from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from products.models import Category, Brand, Product
from .models import Order, OrderItem

class OrderModelTest(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            role='customer'
        )
        self.category = Category.objects.create(name='Test Category')
        self.brand = Brand.objects.create(name='Test Brand')
        self.product = Product.objects.create(
            name='Test Product',
            description='Test description',
            price=100.00,
            category=self.category,
            brand=self.brand,
            stock=50,
            unit='unidad'
        )

    def test_order_creation(self):
        """Test order creation"""
        order = Order.objects.create(
            customer=self.user,
            status='pending',
            payment_method='cash',
            shipping_method='delivery',
            shipping_cost=50.00
        )
        self.assertEqual(order.customer, self.user)
        self.assertEqual(order.status, 'pending')
        self.assertEqual(order.get_total(), 50.00)  # Only shipping cost initially

    def test_order_with_items(self):
        """Test order with items"""
        order = Order.objects.create(
            customer=self.user,
            status='confirmed',
            payment_method='cash',
            shipping_method='delivery',
            shipping_cost=50.00
        )

        order_item = OrderItem.objects.create(
            order=order,
            product=self.product,
            quantity=2,
            price=100.00
        )

        # Refresh order to get updated totals
        order.refresh_from_db()
        self.assertEqual(order.get_subtotal(), 200.00)  # 2 * 100
        self.assertEqual(order.get_total(), 250.00)  # 200 + 50 shipping

class OrderViewTest(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            role='customer'
        )
        self.category = Category.objects.create(name='Test Category')
        self.brand = Brand.objects.create(name='Test Brand')
        self.product = Product.objects.create(
            name='Test Product',
            description='Test description',
            price=100.00,
            category=self.category,
            brand=self.brand,
            stock=50,
            unit='unidad'
        )

    def test_order_list_view_authenticated(self):
        """Test order list view for authenticated user"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('order_list'))
        self.assertEqual(response.status_code, 200)

    def test_order_list_view_unauthenticated(self):
        """Test order list view for unauthenticated user"""
        response = self.client.get(reverse('order_list'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_order_creation(self):
        """Test order creation through checkout"""
        # Add product to cart first
        self.client.login(username='testuser', password='testpass123')
        self.client.post(reverse('cart_add', args=[self.product.id]), {
            'quantity': 2
        })

        # Create order through checkout
        response = self.client.post(reverse('checkout'), {
            'payment_method': 'cash',
            'shipping_method': 'delivery',
            'street': 'Test Street 123',
            'city': 'Test City',
            'state': 'Test State',
            'zip_code': '12345',
            'country': 'Mexico'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after successful order
