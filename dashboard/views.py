from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Sum, Count, F
from django.utils import timezone
from datetime import timedelta
from products.models import Product, Category, Brand
from orders.models import Order
from accounts.models import User
from products.forms import ProductForm, CategoryForm

def is_admin_or_employee(user):
    return user.role in ['admin', 'employee']

@login_required
@user_passes_test(is_admin_or_employee)
def dashboard_view(request):
    # Estadísticas generales
    total_products = Product.objects.filter(is_active=True).count()
    total_orders = Order.objects.count()
    total_customers = User.objects.filter(role='customer').count()
    total_revenue = Order.objects.filter(status='delivered').aggregate(
        total=Sum('total')
    )['total'] or 0

    # Órdenes recientes
    recent_orders = Order.objects.select_related('user').order_by('-created_at')[:10]

    # Productos con stock bajo
    low_stock_products = Product.objects.filter(
        stock__lte=10,  # Umbral configurable
        is_active=True
    ).order_by('stock')[:10]

    # Ventas del mes actual
    current_month = timezone.now().replace(day=1)
    monthly_sales = Order.objects.filter(
        created_at__gte=current_month,
        status='delivered'
    ).aggregate(
        count=Count('id'),
        total=Sum('total')
    )

    context = {
        'total_products': total_products,
        'total_orders': total_orders,
        'total_customers': total_customers,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
        'low_stock_products': low_stock_products,
        'monthly_sales': monthly_sales,
    }
    return render(request, 'dashboard/dashboard.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def reports_view(request):
    return render(request, 'dashboard/reports.html')

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def sales_report_view(request):
    period = request.GET.get('period', 'month')
    now = timezone.now()

    if period == 'day':
        start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
    elif period == 'week':
        start_date = now - timedelta(days=now.weekday())
        start_date = start_date.replace(hour=0, minute=0, second=0, microsecond=0)
    elif period == 'month':
        start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    else:  # year
        start_date = now.replace(month=1, day=1, hour=0, minute=0, second=0, microsecond=0)

    sales_data = Order.objects.filter(
        created_at__gte=start_date,
        status='delivered'
    ).extra(
        select={'date': "DATE(created_at)"}
    ).values('date').annotate(
        count=Count('id'),
        total=Sum('total')
    ).order_by('date')

    # Productos más vendidos
    top_products = Product.objects.filter(
        orderitem__order__created_at__gte=start_date,
        orderitem__order__status='delivered'
    ).annotate(
        total_sold=Sum('orderitem__quantity')
    ).order_by('-total_sold')[:10]

    context = {
        'sales_data': sales_data,
        'top_products': top_products,
        'period': period,
        'start_date': start_date,
    }
    return render(request, 'dashboard/sales_report.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def inventory_report_view(request):
    # Productos con stock bajo
    low_stock = Product.objects.filter(stock__lte=10, is_active=True).order_by('stock')

    # Productos sin stock
    out_of_stock = Product.objects.filter(stock=0, is_active=True)

    # Valor total del inventario
    total_inventory_value = Product.objects.filter(is_active=True).aggregate(
        total=Sum('price' * 'stock')
    )['total'] or 0

    context = {
        'low_stock': low_stock,
        'out_of_stock': out_of_stock,
        'total_inventory_value': total_inventory_value,
    }
    return render(request, 'dashboard/inventory_report.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def customers_report_view(request):
    # Nuevos clientes por mes
    new_customers = User.objects.filter(role='customer').extra(
        select={'month': "DATE_FORMAT(date_joined, '%%Y-%%m')"}
    ).values('month').annotate(
        count=Count('id')
    ).order_by('-month')[:12]

    # Clientes más activos (más pedidos)
    top_customers = User.objects.filter(role='customer').annotate(
        order_count=Count('order')
    ).order_by('-order_count')[:10]

    context = {
        'new_customers': new_customers,
        'top_customers': top_customers,
    }
    return render(request, 'dashboard/customers_report.html', context)

# Product Management Views (Admin Only)
@login_required
@user_passes_test(lambda u: u.role == 'admin')
def product_list_view(request):
    products = Product.objects.all().order_by('-created_at')
    context = {
        'products': products,
    }
    return render(request, 'dashboard/product_list.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def product_add_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto agregado exitosamente.')
            return redirect('dashboard:product_list')
    else:
        form = ProductForm()
    
    context = {
        'form': form,
        'title': 'Agregar Producto',
    }
    return render(request, 'dashboard/product_form.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def product_edit_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado exitosamente.')
            return redirect('dashboard:product_list')
    else:
        form = ProductForm(instance=product)
    
    context = {
        'form': form,
        'product': product,
        'title': 'Editar Producto',
    }
    return render(request, 'dashboard/product_form.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def product_delete_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Producto eliminado exitosamente.')
        return redirect('dashboard:product_list')
    
    context = {
        'product': product,
    }
    return render(request, 'dashboard/product_confirm_delete.html', context)

# Category Management Views (Admin Only)
@login_required
@user_passes_test(lambda u: u.role == 'admin')
def category_list_view(request):
    categories = Category.objects.all().order_by('name')
    context = {
        'categories': categories,
    }
    return render(request, 'dashboard/category_list.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def category_add_view(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría agregada exitosamente.')
            return redirect('dashboard:category_list')
    else:
        form = CategoryForm()
    
    context = {
        'form': form,
        'title': 'Agregar Categoría',
    }
    return render(request, 'dashboard/category_form.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def category_edit_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría actualizada exitosamente.')
            return redirect('dashboard:category_list')
    else:
        form = CategoryForm(instance=category)
    
    context = {
        'form': form,
        'category': category,
        'title': 'Editar Categoría',
    }
    return render(request, 'dashboard/category_form.html', context)

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def category_delete_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Categoría eliminada exitosamente.')
        return redirect('dashboard:category_list')
    
    context = {
        'category': category,
    }
    return render(request, 'dashboard/category_confirm_delete.html', context)

@login_required
@user_passes_test(is_admin_or_employee)
def stock_view(request):
    if request.method == 'POST':
        pk, value = request.POST.get('pk', ''), request.POST.get('stock', '')
        if pk.isdigit() and value.isdigit():
            Product.objects.filter(pk=pk).update(stock=int(value))
            messages.success(request, 'Stock actualizado.')
        return redirect('dashboard:stock')
    return render(request, 'dashboard/stock.html', {'products': Product.objects.order_by('stock', 'name')})

@login_required
@user_passes_test(is_admin_or_employee)
def orders_view(request):
    if request.method == 'POST':
        order = get_object_or_404(Order, pk=request.POST.get('pk'))
        status = request.POST.get('status')
        if status in dict(Order.STATUS_CHOICES) and order.status != status:
            if status == 'cancelled' and order.status != 'cancelled':
                for item in order.items.select_related('product'):
                    Product.objects.filter(pk=item.product_id).update(stock=F('stock') + item.quantity)
            order.status = status
            order.save()
            messages.success(request, f'Pedido #{order.id} actualizado.')
        return redirect('dashboard:orders')
    orders = Order.objects.select_related('user').prefetch_related('items__product').order_by('-created_at')
    return render(request, 'dashboard/orders.html', {'orders': orders, 'statuses': Order.STATUS_CHOICES})
