from django.shortcuts import render


products = [
    {
        "id": 1,
        "name": "Adjustable Laptop Stand",
        "price": 8500,
        "description": "Improve your desk comfort with an adjustable stand.",
        "image": "laptop-stand.jpg",
    },
    {
        "id": 2,
        "name": "Premium Desk Mat",
        "price": 6200,
        "description": "A smooth and elegant surface for your workspace.",
        "image": "desk-mat.jpg",
    },
    {
        "id": 3,
        "name": "Minimalist Desk Lamp",
        "price": 14800,
        "description": "Simple lighting for a focused workspace.",
        "image": "desk-lamp.jpg",
    },
    {
        "id": 4,
        "name": "Wooden Desk Organizer",
        "price": 9400,
        "description": "Keep your everyday desk essentials organized.",
        "image": "wooden-organizer.jpg",
    },
    {
        "id": 5,
        "name": "Cable Management Kit",
        "price": 3900,
        "description": "Keep cables neat and organized.",
        "image": "cable-kit.jpg",
    },
    {
        "id": 6,
        "name": "Monitor Stand",
        "price": 16500,
        "description": "A practical addition to your desk setup.",
        "image": "monitor-stand.jpg",
    },
    {
        "id": 7,
        "name": "Wireless Charging Stand",
        "price": 7800,
        "description": "A convenient charging solution for your desk.",
        "image": "headphone-stand.jpg",
    },
    {
        "id": 8,
        "name": "Premium Mouse Pad",
        "price": 4200,
        "description": "A comfortable surface for everyday work.",
        "image": "mouse-pad.jpg",
    },
    {
        "id": 9,
        "name": "Headphone Stand",
        "price": 6900,
        "description": "A simple way to organize your headphones.",
        "image": "headphone-stand.jpg",
    },
    {
        "id": 10,
        "name": "Laptop Sleeve",
        "price": 5400,
        "description": "A protective sleeve for your laptop.",
        "image": "laptop-stand.jpg",
    },
    {
        "id": 11,
        "name": "Desktop Storage Tray",
        "price": 4600,
        "description": "Store small workspace essentials neatly.",
        "image": "storage-tray.jpg",
    },
    {
        "id": 12,
        "name": "Minimalist Pen Holder",
        "price": 3200,
        "description": "Keep your stationery in one place.",
        "image": "pen-holder.jpg",
    },
]


def home(request):
    context = {
        "products": products,
        "featured_products": products[:6],
    }
    return render(request, "store/home.html", context)


def products_page(request):
    context = {
        "products": products,
    }
    return render(request, "store/products.html", context)


def about(request):
    return render(request, "store/about.html")


def cart(request):
    return render(request, "store/cart.html")


def checkout(request):
    return render(request, "store/checkout.html")


def product_detail(request, product_id):
    selected_product = next(
        (product for product in products if product["id"] == product_id),
        None
    )

    return render(
        request,
        "store/product_detail.html",
        {"product": selected_product}
    )
