from django.shortcuts import render, redirect
from .models import Product, Order
from .cart import Cart

def home(request):
    products = Product.objects.all()
    return render(request, "store/products.html", {"products": products})


def add_to_cart(request, id):
    cart = Cart(request)
    cart.add(str(id))
    return redirect('home')


def cart_view(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())

    total = sum(p.price * cart[str(p.id)] for p in products)

    return render(request, "store/cart.html", {
        "products": products,
        "total": total
    })


def checkout(request):
    if request.method == "POST":
        Order.objects.create(
            name=request.POST['name'],
            address=request.POST['address'],
            phone=request.POST['phone'],
            total=request.POST['total']
        )

        return redirect('home')

    return render(request, "store/checkout.html")