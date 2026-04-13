from django.shortcuts import render, redirect

PRODUCTS = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Dal", "price": 120},
    {"id": 3, "name": "Oil", "price": 150},
]

def get_cart(request):
    return request.session.get("cart", {})

def save_cart(request, cart):
    request.session["cart"] = cart

def home(request):
    return render(request, "home.html", {"products": PRODUCTS})

def add_to_cart(request, pid):
    cart = get_cart(request)
    cart[str(pid)] = cart.get(str(pid), 0) + 1
    save_cart(request, cart)
    return redirect("home")

def cart(request):
    cart = get_cart(request)

    items = []
    total = 0

    for p in PRODUCTS:
        qty = cart.get(str(p["id"]), 0)
        if qty > 0:
            item_total = qty * p["price"]
            total += item_total
            items.append({
                "name": p["name"],
                "qty": qty,
                "price": p["price"],
                "total": item_total
            })

    return render(request, "cart.html", {"items": items, "total": total})