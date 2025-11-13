from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from products.models import Product
from .models import Cart, CartItem

@login_required
def cart_detail_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.all()
    cart_total = cart.total_price
    return render(request, 'cart/cart_detail.html', {
        'cart': cart,
        'cart_items': cart_items,
        'cart_total': cart_total
    })

@login_required
def add_to_cart_view(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item, item_created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )

    if not item_created:
        if cart_item.quantity < product.stock:
            cart_item.quantity += 1
            cart_item.save()
            messages.success(request, f'{product.name} agregado al carrito')
        else:
            messages.warning(request, f'No hay suficiente stock de {product.name}')
    else:
        messages.success(request, f'{product.name} agregado al carrito')

    return redirect('cart:cart_detail')

@login_required
def remove_from_cart_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = get_object_or_404(Cart, user=request.user)
    cart_item = get_object_or_404(CartItem, cart=cart, product=product)

    cart_item.delete()
    messages.success(request, f'{product.name} eliminado del carrito')
    return redirect('cart:cart_detail')

@login_required
def update_cart_view(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id, is_active=True)
        cart = get_object_or_404(Cart, user=request.user)
        cart_item = get_object_or_404(CartItem, cart=cart, product=product)

        quantity = int(request.POST.get('quantity', 1))

        if quantity <= 0:
            cart_item.delete()
            messages.success(request, f'{product.name} eliminado del carrito')
        elif quantity <= product.stock:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, f'Cantidad de {product.name} actualizada')
        else:
            messages.warning(request, f'No hay suficiente stock de {product.name}')

    return redirect('cart:cart_detail')

@login_required
def clear_cart_view(request):
    cart = get_object_or_404(Cart, user=request.user)
    cart.items.all().delete()
    messages.success(request, 'Carrito vaciado')
    return redirect('cart:cart_detail')
