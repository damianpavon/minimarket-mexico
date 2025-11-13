from django.db import models
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"

class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Promotion(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.discount_percentage}%)"

class Product(models.Model):
    UNIT_CHOICES = [
        ('kg', 'Kilogramo'),
        ('g', 'Gramo'),
        ('l', 'Litro'),
        ('ml', 'Mililitro'),
        ('unit', 'Unidad'),
        ('pack', 'Paquete'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='products')
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default='unit')
    weight_volume = models.DecimalField(max_digits=10, decimal_places=2, help_text="Peso o volumen según la unidad")
    promotions = models.ManyToManyField(Promotion, blank=True, related_name='products')
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('product_detail', args=[str(self.id)])

    @property
    def discounted_price(self):
        """Calcula el precio con descuento si hay promociones activas"""
        active_promotions = self.promotions.filter(is_active=True, start_date__lte=models.functions.Now(), end_date__gte=models.functions.Now())
        if active_promotions.exists():
            max_discount = active_promotions.aggregate(models.Max('discount_percentage'))['discount_percentage__max']
            return self.price * (1 - max_discount / 100)
        return self.price

    @property
    def is_on_promotion(self):
        return self.promotions.filter(is_active=True, start_date__lte=models.functions.Now(), end_date__gte=models.functions.Now()).exists()
