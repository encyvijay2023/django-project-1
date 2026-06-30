from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category

def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, "index.html", {
        "products": products,
        "category": categories
    })


def category(request, id):
    products = Product.objects.filter(category_id=id)
    return render(request, "category.html", {"products": products})


def add_product(request):
    if request.method == "POST":
        Product.objects.create(
            name=request.POST['name'],
            price=request.POST['price'],
            category_id=request.POST['category'],
            image=request.FILES['image']
        )
        return redirect('index')

    category = Category.objects.all()
    return render(request, "add_product.html", {"category": category})


def delete_product(request, id):
    if request.method == "POST":
        product = get_object_or_404(Product, id=id)
        product.delete()
    return redirect('index')


def update_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.name = request.POST['name']
        product.price = request.POST['price']

        if 'image' in request.FILES:
            product.image = request.FILES['image']

        product.save()
        return redirect('index')

    return render(request, "update_product.html", {"product": product})


def purchase(request):
    return render(request, "success.html")