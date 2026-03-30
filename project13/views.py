from django.shortcuts import render
from . models import Product

def search_products(request):
    products = Product.objects.filter(name__icontains="phone")
    return render(request,"search_products.html",{"products":products})

def expensive_products(request):
    products = Product.objects.filter(price__gt=20000)
    return render(request,"expensive_products.html",{"products":products})

def cheap_products(request):
    products = Product.objects.filter(price__lt=20000)
    return render(request,"cheap_products.html",{"products":products})

def products_price_range(request):
    products = Product.objects.filter(price__range=(10000,40000))
    return render(request,"products_price_range.html",{"products":products})

def products_in_categories(request):
    products = Product.objects.filter(category__name__in=["Electronics","Accessories"])
    return render(request,"products_in_categories.html",{"products":products})

