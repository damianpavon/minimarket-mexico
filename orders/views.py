from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, UpdateView
from django.urls import reverse
from django.db import transaction
from products.models import Product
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
    if request.method == 'POST':
        delivery_type = 'delivery' if request.POST.get('delivery_type') == 'delivery' else 'pickup'
        address = request.POST.get('address', '').strip()
        if delivery_type == 'delivery' and not address:
            messages.error(request, 'Escribe la dirección de despacho')
            return redirect('orders:checkout')
        try:
            with transaction.atomic():
                order = Order.objects.create(user=request.user, delivery_type=delivery_type,
                                             notes=f'Dirección: {address}' if address else '', status='pending')
                for item in cart.items.select_related('product'):
                    product = Product.objects.select_for_update().get(pk=item.product_id)
                    if item.quantity > product.stock:
                        raise ValueError(f'No hay suficiente stock de {product.name}')
                    OrderItem.objects.create(order=order, product=product, quantity=item.quantity,
                                             unit_price=product.discounted_price)
                    product.stock -= item.quantity
                    product.save()
                order.calculate_totals()
                cart.items.all().delete()
        except ValueError as e:
            messages.error(request, str(e))
            return redirect('cart:cart_detail')
        messages.success(request, f'Pedido #{order.id} creado. Pagas al recibir o retirar.')
        return redirect('orders:order_detail', pk=order.pk)
    return render(request, 'orders/checkout.html', {'cart': cart})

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
