from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Product, Category, Brand

def home_view(request):
    featured_products = Product.objects.filter(is_active=True)[:8]
    categories = Category.objects.all()[:6]
    return render(request, 'products/home.html', {
        'featured_products': featured_products,
        'categories': categories,
    })

def product_list_view(request):
    products = Product.objects.filter(is_active=True)
    category_id = request.GET.get('category')
    brand_id = request.GET.get('brand')
    promotion_id = request.GET.get('promotion')
    search_query = request.GET.get('q')
    sort_by = request.GET.get('sort', 'name')

    # Filtros
    if category_id:
        products = products.filter(category_id=category_id)
    if brand_id:
        products = products.filter(brand_id=brand_id)
    if promotion_id:
        products = products.filter(promotions__id=promotion_id)
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(category__name__icontains=search_query) |
            Q(brand__name__icontains=search_query)
        )

    # Ordenamiento
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-created_at')
    else:
        products = products.order_by('name')

    # Paginación
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'products': page_obj,  # Agregar esta línea para compatibilidad con el template
        'total_products': products.count(),
        'is_paginated': page_obj.has_other_pages(),
        'categories': Category.objects.all(),
        'brands': Brand.objects.all(),
        'current_category': category_id,
        'current_brand': brand_id,
        'current_promotion': promotion_id,
        'search_query': search_query,
        'sort_by': sort_by,
    }
    return render(request, 'products/product_list.html', context)

def product_detail_view(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(pk=product.pk)[:4]

    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'products/product_detail.html', context)

def category_list_view(request):
    categories = Category.objects.all()
    return render(request, 'products/category_list.html', {'categories': categories})

def category_detail_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    products = Product.objects.filter(category=category, is_active=True)

    # Filtros adicionales
    brand_id = request.GET.get('brand')
    sort_by = request.GET.get('sort', 'name')

    if brand_id:
        products = products.filter(brand_id=brand_id)

    # Ordenamiento
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-created_at')
    else:
        products = products.order_by('name')

    # Paginación
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'category': category,
        'products': page_obj,
        'brands': Brand.objects.filter(products__category=category).distinct(),
        'current_brand': brand_id,
        'sort_by': sort_by,
    }
    return render(request, 'products/category_detail.html', context)

def brand_list_view(request):
    brands = Brand.objects.all()
    return render(request, 'products/brand_list.html', {'brands': brands})

def brand_detail_view(request, pk):
    brand = get_object_or_404(Brand, pk=pk)
    products = Product.objects.filter(brand=brand, is_active=True)
    return render(request, 'products/brand_detail.html', {
        'brand': brand,
        'products': products,
    })

def search_view(request):
    query = request.GET.get('q', '')
    products = Product.objects.filter(
        Q(name__icontains=query) |
        Q(description__icontains=query) |
        Q(category__name__icontains=query) |
        Q(brand__name__icontains=query),
        is_active=True
    )[:20]

    return render(request, 'products/search_results.html', {
        'query': query,
        'products': products,
    })
