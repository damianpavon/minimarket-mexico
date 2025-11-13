from django.contrib import admin
from .models import ShippingAddress, PaymentMethod, Order, OrderItem

@admin.register(ShippingAddress)
class ShippingAddressAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'city', 'state', 'is_default', 'created_at')
    list_filter = ('is_default', 'created_at', 'state')
    search_fields = ('user__username', 'full_name', 'city', 'address_line_1')
    ordering = ('-created_at',)

@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ('user', 'payment_type', 'provider', 'last_four', 'is_default', 'created_at')
    list_filter = ('payment_type', 'is_default', 'created_at')
    search_fields = ('user__username', 'provider')
    ordering = ('-created_at',)

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    readonly_fields = ('product', 'quantity', 'unit_price', 'total_price')
    can_delete = False
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'delivery_type', 'total', 'created_at', 'updated_at')
    list_filter = ('status', 'delivery_type', 'created_at', 'updated_at')
    search_fields = ('user__username', 'id')
    ordering = ('-created_at',)
    readonly_fields = ('subtotal', 'shipping_cost', 'total', 'created_at', 'updated_at')
    inlines = [OrderItemInline]

    fieldsets = (
        ('Información del Pedido', {
            'fields': ('user', 'status', 'delivery_type')
        }),
        ('Dirección y Pago', {
            'fields': ('shipping_address', 'payment_method')
        }),
        ('Totales', {
            'fields': ('subtotal', 'shipping_cost', 'total', 'notes')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    def save_model(self, request, obj, form, change):
        if change:  # Si es una edición
            obj.calculate_totals()
        super().save_model(request, obj, form, change)
