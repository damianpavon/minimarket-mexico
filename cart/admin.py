from django.contrib import admin
from .models import Cart, CartItem

class CartItemInline(admin.TabularInline):
    model = CartItem
    readonly_fields = ('product', 'quantity', 'total_price')
    can_delete = True
    extra = 0

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_items', 'total_price', 'updated_at')
    search_fields = ('user__username', 'user__email')
    ordering = ('-updated_at',)
    inlines = [CartItemInline]
    readonly_fields = ('total_items', 'total_price')

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'product', 'quantity', 'total_price')
    list_filter = ('cart__user', 'product__category')
    search_fields = ('cart__user__username', 'product__name')
    ordering = ('-cart__updated_at',)
    readonly_fields = ('total_price',)
