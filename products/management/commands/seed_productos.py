import random
from itertools import product as combos
from django.core.management.base import BaseCommand
from products.models import Brand, Category, Product

# categoría -> (productos base con precio en CLP, marcas, tamaños (texto, unidad, cantidad, factor de precio))
DATOS = {
    'Alcoholes': (
        {'Cerveza lager': 1100, 'Cerveza stout': 1500, 'Cerveza IPA': 1800, 'Vino tinto carmenere': 3900, 'Vino tinto cabernet': 3800,
         'Vino blanco sauvignon': 3700, 'Vino rosé': 3600, 'Espumante brut': 5500, 'Pisco 35°': 6500, 'Pisco 40°': 8500,
         'Ron añejo': 9500, 'Whisky': 14000, 'Vodka': 8000, 'Gin': 11000, 'Tequila': 12000, 'Licor de café': 7000},
        ['Doña Elvira', 'Valle Claro', 'Costa Norte', 'Viña del Sol', 'Cordillera', 'Los Andes', 'Elqui', 'Reserva Real', 'Don Matías', 'Brisa Austral'],
        [('350 cc', 'ml', 350, 0.6), ('750 cc', 'ml', 750, 1), ('1 L', 'l', 1, 1.3), ('Pack 6 x 350 cc', 'pack', 2.1, 3.2)]),
    'Fiambrería': (
        {'Jamón acaramelado': 3200, 'Jamón pierna': 3000, 'Jamón de pavo': 3400, 'Salame': 4200, 'Mortadela': 2200, 'Queso gauda': 4500,
         'Queso mantecoso': 4300, 'Queso chanco': 4000, 'Queso cheddar': 4800, 'Queso crema': 2800, 'Salchicha': 2500, 'Longaniza': 3600,
         'Pastrami': 5200, 'Paté': 1800, 'Arrollado de pollo': 3300, 'Prieta': 2900},
        ['Campo Lindo', 'La Granja', 'El Fogón', 'Don Pedro', 'Santa Rosa', 'Valle Verde', 'Casa Italia', 'La Aldea', 'Sabor Sureño', 'Del Huerto'],
        [('150 g', 'g', 150, 0.6), ('250 g', 'g', 250, 1), ('500 g', 'g', 500, 1.9), ('1 kg', 'kg', 1, 3.6)]),
    'Lácteos': (
        {'Leche entera': 1100, 'Leche semidescremada': 1100, 'Leche descremada': 1100, 'Leche sin lactosa': 1500, 'Yogur natural': 1900,
         'Yogur de frutilla': 1100, 'Yogur de vainilla': 1100, 'Yogur griego': 1600, 'Mantequilla': 2600, 'Margarina': 1700,
         'Crema para batir': 1500, 'Manjar': 1800, 'Leche condensada': 1900, 'Queso fresco': 2400, 'Flan': 900, 'Leche chocolatada': 800},
        ['Alba', 'Del Valle', 'Pradera', 'Sur Lácteo', 'La Vaquita', 'Colún Campo', 'Granja Blanca', 'Sabores del Sur', 'Nube', 'Pampa'],
        [('200 ml', 'ml', 200, 0.5), ('500 g', 'g', 500, 1), ('1 L', 'l', 1, 1.6), ('Pack 6 unidades', 'pack', 6, 3.8)]),
    'Abarrotes': (
        {'Arroz grado 1': 1500, 'Arroz integral': 1900, 'Fideos spaghetti': 950, 'Fideos corbata': 950, 'Fideos tallarín': 950, 'Aceite vegetal': 2300,
         'Aceite de oliva': 6500, 'Azúcar': 1200, 'Sal de mar': 700, 'Harina sin polvos': 1100, 'Lentejas': 1600, 'Porotos': 1700, 'Garbanzos': 1800,
         'Atún en agua': 1700, 'Salsa de tomate': 800, 'Mayonesa': 2200, 'Ketchup': 1700, 'Café instantáneo': 4500, 'Té negro': 1900, 'Galletas de agua': 800,
         'Cereal de maíz': 2600, 'Mermelada de damasco': 1900, 'Avena': 1400, 'Pan de molde': 2100, 'Detergente': 3500, 'Papel higiénico': 4200, 'Bebida cola': 1900, 'Jugo de naranja': 1500},
        ['Maestro', 'Don Juan', 'Costanera', 'El Chacarero', 'Selecta', 'La Cosecha', 'Marinero', 'Sol Naciente', 'Hogar', 'Despensa'],
        [('500 g', 'g', 500, 0.6), ('1 kg', 'kg', 1, 1), ('900 ml', 'ml', 900, 1.1), ('Pack 3 unidades', 'pack', 3, 2.5)]),
}

class Command(BaseCommand):
    help = 'Carga más de 1000 productos de ejemplo (se puede repetir sin duplicar).'

    def handle(self, *args, **options):
        rnd = random.Random(2026)
        existentes = set(Product.objects.values_list('name', flat=True))
        nuevos = []
        for cat_name, (bases, marcas, tamanos) in DATOS.items():
            cat, _ = Category.objects.get_or_create(name=cat_name)
            brands = {m: Brand.objects.get_or_create(name=m)[0] for m in marcas}
            for (base, precio), marca, (txt, unidad, cant, factor) in combos(bases.items(), marcas, tamanos):
                nombre = f'{base} {marca} {txt}'
                if nombre in existentes:
                    continue
                existentes.add(nombre)
                p = round(precio * factor * rnd.uniform(0.85, 1.25) / 10) * 10
                stock = 0 if rnd.random() < 0.04 else rnd.choice([3, 5, 8, 12, 20, 30, 45, 60, 90, 120])
                nuevos.append(Product(name=nombre, description=f'{base} de la marca {marca}, formato {txt}.', price=max(p, 290),
                                      stock=stock, category=cat, brand=brands[marca], unit=unidad, weight_volume=cant))
        Product.objects.bulk_create(nuevos, batch_size=500)
        self.stdout.write(self.style.SUCCESS(f'Productos creados: {len(nuevos)}. Total en tienda: {Product.objects.count()}'))
