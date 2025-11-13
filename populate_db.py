#!/usr/bin/env python
import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'minimarket.settings')
django.setup()

from accounts.models import User
from products.models import Category, Brand, Product

def populate_database():
    print("Creando datos de ejemplo...")

    # Crear categorías de ejemplo
    categories = ['Alimentos', 'Bebidas', 'Limpieza', 'Higiene Personal']
    for cat_name in categories:
        Category.objects.get_or_create(name=cat_name)
    print(f"Creadas {len(categories)} categorías")

    # Crear marcas de ejemplo
    brands = ['Coca-Cola', 'Sabritas', 'Colgate', 'P&G']
    for brand_name in brands:
        Brand.objects.get_or_create(name=brand_name)
    print(f"Creadas {len(brands)} marcas")

    # Crear productos de ejemplo
    products_data = [
        {'name': 'Coca-Cola 2L', 'price': 25.00, 'stock': 100, 'category': 'Bebidas', 'brand': 'Coca-Cola', 'unit': 'unit', 'weight_volume': 2.0},
        {'name': 'Sabritas Original 45g', 'price': 15.00, 'stock': 200, 'category': 'Alimentos', 'brand': 'Sabritas', 'unit': 'pack', 'weight_volume': 0.045},
        {'name': 'Colgate Total 75ml', 'price': 35.00, 'stock': 50, 'category': 'Higiene Personal', 'brand': 'Colgate', 'unit': 'unit', 'weight_volume': 0.075},
        {'name': 'Ariel 1kg', 'price': 45.00, 'stock': 30, 'category': 'Limpieza', 'brand': 'P&G', 'unit': 'kg', 'weight_volume': 1.0},
    ]

    for prod_data in products_data:
        cat = Category.objects.get(name=prod_data['category'])
        brand = Brand.objects.get(name=prod_data['brand'])
        Product.objects.get_or_create(
            name=prod_data['name'],
            defaults={
                'description': f'Producto {prod_data["name"]}',
                'price': prod_data['price'],
                'stock': prod_data['stock'],
                'category': cat,
                'brand': brand,
                'unit': prod_data['unit'],
                'weight_volume': prod_data['weight_volume'],
            }
        )
    print(f"Creados {len(products_data)} productos")

    print("Datos de ejemplo creados exitosamente!")

if __name__ == '__main__':
    populate_database()
