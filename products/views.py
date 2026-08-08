from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, render

from categories.models import Category
from .models import Product


def home(request):
    categories = Category.objects.annotate(product_count=Count('products')).order_by('name')[:6]
    featured_products = Product.objects.filter(featured=True, available=True)[:6]
    latest_products = Product.objects.filter(available=True).order_by('-created_at')[:6]
    offers = Product.objects.filter(discount__gt=0, available=True).order_by('-discount')[:6]
    total_products = Product.objects.count()
    return render(request, 'home.html', {
        'categories': categories,
        'featured_products': featured_products,
        'latest_products': latest_products,
        'offers': offers,
        'total_products': total_products,
    })


def product_list(request):
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')
    products = Product.objects.filter(available=True)
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category_slug:
        products = products.filter(category__slug=category_slug)

    categories = Category.objects.annotate(product_count=Count('products')).order_by('name')
    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories,
        'query': query,
        'selected_category': category_slug,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'products/product_detail.html', {
        'product': product,
    })


def offer_list(request):
    products = Product.objects.filter(discount__gt=0, available=True).order_by('-discount')
    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': Category.objects.annotate(product_count=Count('products')).order_by('name'),
        'query': '',
        'selected_category': '',
        'offers_view': True,
    })
