from django.contrib import admin
from .models import Category, Brand, Promotion, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)

@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ('name', 'discount_percentage', 'is_active', 'start_date', 'end_date')
    list_filter = ('is_active', 'start_date', 'end_date')
    search_fields = ('name', 'description')
    ordering = ('-start_date',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'brand', 'price', 'stock', 'is_active', 'created_at')
    list_filter = ('is_active', 'category', 'brand', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)
    readonly_fields = ('discounted_price',)

    fieldsets = (
        ('Información Básica', {
            'fields': ('name', 'description', 'category', 'brand')
        }),
        ('Precios y Stock', {
            'fields': ('price', 'stock', 'promotions')
        }),
        ('Especificaciones', {
            'fields': ('unit', 'weight_volume', 'image')
        }),
        ('Estado', {
            'fields': ('is_active', 'created_at', 'updated_at', 'discounted_price')
        }),
    )

    def discounted_price(self, obj):
        return obj.discounted_price
    discounted_price.short_description = 'Precio con Descuento'
