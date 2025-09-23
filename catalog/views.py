from django.shortcuts import render, get_object_or_404
from .models import Product


def product_list(request):
    products = Product.objects.all().prefetch_related('images', 'tags')
    return render(request, 'catalog/list.html', {"products": products})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'catalog/detail.html', {"product": product})
