from django.shortcuts import render, get_object_or_404
from .models import Category, Product

# Shirts list page
def shirts_list(request):
    category = get_object_or_404(Category, slug="shirts")
    products = category.products.filter(active=True)
    return render(request, "shopp/shirts.html", {"category": category, "products": products})

# Pants list page
def pants_list(request):
    category = get_object_or_404(Category, slug="pants")
    products = category.products.filter(active=True)
    return render(request, "shopp/pants.html", {"category": category, "products": products})

# Shirt detail page
def shirt_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, category__slug="shirts", active=True)
    return render(request, "shopp/shirt_detail.html", {"product": product})

# Pant detail page
def pant_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, category__slug="pants", active=True)
    return render(request, "shopp/pant_detail.html", {"product": product})

def extra_list(request):
    category = get_object_or_404(Category, slug="extra")
    products = category.products.filter(active=True)
    return render(request, "shopp/extra.html", {"category": category, "products": products})

# Shirt detail page
def extra_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, category__slug="extra", active=True)
    return render(request, "shopp/extra_detail.html", {"product": product})
