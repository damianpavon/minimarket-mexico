from django.test import TestCase
from django.urls import reverse
from .models import Category, Brand, Product, Promotion

class ProductModelTest(TestCase):
    def setUp(self):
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

    def test_product_creation(self):
        """Test product creation"""
        self.assertEqual(self.product.name, 'Test Product')
        self.assertEqual(self.product.price, 100.00)
        self.assertEqual(self.product.stock, 50)
        self.assertTrue(self.product.is_in_stock())

    def test_product_str(self):
        """Test product string representation"""
        self.assertEqual(str(self.product), 'Test Product')

    def test_low_stock_product(self):
        """Test product with low stock"""
        low_stock_product = Product.objects.create(
            name='Low Stock Product',
            description='Low stock test',
            price=50.00,
            category=self.category,
            brand=self.brand,
            stock=5,
            unit='unidad'
        )
        self.assertTrue(low_stock_product.is_in_stock())

class ProductViewTest(TestCase):
    def setUp(self):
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

    def test_product_list_view(self):
        """Test product list view"""
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Product')

    def test_product_detail_view(self):
        """Test product detail view"""
        response = self.client.get(reverse('product_detail', args=[self.product.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Product')

class PromotionTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Test Category')
        self.brand = Brand.objects.create(name='Test Brand')
        self.promotion = Promotion.objects.create(
            name='Test Promotion',
            discount_percentage=20.00,
            is_active=True,
            start_date='2024-01-01',
            end_date='2024-12-31'
        )
        self.product = Product.objects.create(
            name='Test Product',
            description='Test description',
            price=100.00,
            category=self.category,
            brand=self.brand,
            stock=50,
            unit='unidad'
        )
        self.product.promotions.add(self.promotion)

    def test_promotion_discount(self):
        """Test promotion discount calculation"""
        discounted_price = self.product.get_discounted_price()
        expected_price = 80.00  # 100 - 20%
        self.assertEqual(discounted_price, expected_price)
