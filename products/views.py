from django.db.models import Count, Q, Sum
from django.shortcuts import get_object_or_404, render, redirect

from categories.models import Category
from .models import Product, Tag
from .forms import ProductModelForm, ProductFormSet, SearchForm, ProductFormSet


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
    products = Product.objects.filter(available=True).select_related('category').prefetch_related('tags')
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
    product = get_object_or_404(Product.objects.select_related('category').prefetch_related('tags'), slug=slug)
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


# Demonstration view using many QuerySet methods (at least 7)
def query_demo(request):
    # 1. filter
    high_price = Product.objects.filter(price__gte=100)
    # 2. exclude
    not_available = Product.objects.exclude(available=True)
    # 3. order_by
    ordered = Product.objects.order_by('price')[:10]
    # 4. annotate and aggregate
    with_counts = Product.objects.values('category__name').annotate(total=Count('id')).order_by('-total')
    # 5. select_related
    select_rel = Product.objects.select_related('category')[:10]
    # 6. prefetch_related
    prefetch = Product.objects.prefetch_related('tags')[:10]
    # 7. values / values_list / distinct / count / exists etc.
    names = Product.objects.values_list('name', flat=True)[:20]
    total_products = Product.objects.count()
    has_offers = Product.objects.filter(discount__gt=0).exists()

    context = {
        'high_price': high_price,
        'not_available': not_available,
        'ordered': ordered,
        'with_counts': with_counts,
        'select_rel': select_rel,
        'prefetch': prefetch,
        'names': names,
        'total_products': total_products,
        'has_offers': has_offers,
    }
    return render(request, 'products/query_demo.html', context)


# Example of creating/editing a product using a ModelForm
def product_create(request):
    if request.method == 'POST':
        form = ProductModelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('products')
    else:
        form = ProductModelForm()
    return render(request, 'products/product_form.html', {'form': form})


# Example of bulk edit using a ModelFormSet
from django.forms import modelformset_factory


def product_bulk_edit(request):
    ProductFormSet = modelformset_factory(Product, form=ProductModelForm, extra=0)
    if request.method == 'POST':
        formset = ProductFormSet(request.POST, request.FILES)
        if formset.is_valid():
            formset.save()
            return redirect('products')
    else:
        formset = ProductFormSet(queryset=Product.objects.all())
    return render(request, 'products/product_bulk_edit.html', {'formset': formset})
