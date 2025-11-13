from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, UpdateView
from django.urls import reverse
from cart.models import Cart
from .models import Order, OrderItem, ShippingAddress, PaymentMethod
from .forms import ShippingAddressForm, PaymentMethodForm

@login_required
def order_list_view(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})

@login_required
def order_detail_view(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})

@login_required
def checkout_view(request):
    cart = get_object_or_404(Cart, user=request.user)

    if not cart.items.exists():
        messages.warning(request, 'Tu carrito está vacío')
        return redirect('cart:cart_detail')

    shipping_addresses = ShippingAddress.objects.filter(user=request.user)
    payment_methods = PaymentMethod.objects.filter(user=request.user)

    if request.method == 'POST':
        shipping_address_id = request.POST.get('shipping_address')
        payment_method_id = request.POST.get('payment_method')
        delivery_type = request.POST.get('delivery_type', 'delivery')

        if not shipping_address_id or not payment_method_id:
            messages.error(request, 'Selecciona una dirección de envío y método de pago')
            return redirect('orders:checkout')

        shipping_address = get_object_or_404(ShippingAddress, id=shipping_address_id, user=request.user)
        payment_method = get_object_or_404(PaymentMethod, id=payment_method_id, user=request.user)

        # Crear pedido
        order = Order.objects.create(
            user=request.user,
            shipping_address=shipping_address,
            payment_method=payment_method,
            delivery_type=delivery_type,
            status='pending'
        )

        # Crear items del pedido y reducir stock
        for cart_item in cart.items.all():
            if cart_item.quantity > cart_item.product.stock:
                messages.error(request, f'No hay suficiente stock de {cart_item.product.name}')
                order.delete()
                return redirect('cart:cart_detail')

            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                unit_price=cart_item.product.discounted_price
            )

            # Reducir stock
            cart_item.product.stock -= cart_item.quantity
            cart_item.product.save()

        # Calcular totales
        order.calculate_totals()
        order.save()

        # Vaciar carrito
        cart.items.all().delete()

        messages.success(request, f'Pedido #{order.id} creado exitosamente')
        return redirect('orders:order_detail', pk=order.pk)

    context = {
        'cart': cart,
        'shipping_addresses': shipping_addresses,
        'payment_methods': payment_methods,
    }
    return render(request, 'orders/checkout.html', context)

@login_required
def create_order_view(request):
    # Esta vista podría usarse para crear pedidos directos sin carrito
    return redirect('orders:checkout')

class UpdateOrderStatusView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Order
    fields = ['status']
    template_name = 'orders/update_status.html'

    def test_func(self):
        return self.request.user.role in ['admin', 'employee']

    def get_success_url(self):
        return reverse('orders:order_detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, f'Estado del pedido #{self.object.id} actualizado')
        return super().form_valid(form)
