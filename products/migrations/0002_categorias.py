from django.db import migrations

def crear(apps, schema_editor):
    Category = apps.get_model('products', 'Category')
    for name in ['Alcoholes', 'Fiambrería', 'Lácteos', 'Abarrotes']:
        Category.objects.get_or_create(name=name)

class Migration(migrations.Migration):
    dependencies = [('products', '0001_initial')]
    operations = [migrations.RunPython(crear, migrations.RunPython.noop)]
