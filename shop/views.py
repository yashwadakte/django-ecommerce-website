from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import Product, Cart, Order, OrderItem, Contact


def product_list(request):
    products = Product.objects.all()

    search = request.GET.get('search', '')
    category = request.GET.get('category', '')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    sort = request.GET.get('sort')

    if search:
        products = products.filter(name__icontains=search)

    if category:
        products = products.filter(category=category)

    if min_price:
        products = products.filter(price__gte=min_price)

    if max_price:
        products = products.filter(price__lte=max_price)

    if sort == 'low':
        products = products.order_by('price')
    elif sort == 'high':
        products = products.order_by('-price')

    paginator = Paginator(products, 6)
    page = request.GET.get('page')
    products = paginator.get_page(page)

    return render(request, 'products.html', {
        'products': products,
        'search': search,
        'category': category,
        'min_price': min_price,
        'max_price': max_price,
        'sort': sort,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'product_detail.html', {'product': product})


def add_to_cart(request, id):
    if not request.user.is_authenticated:
        return redirect('/admin/')

    product = Product.objects.get(id=id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('/')


def cart_view(request):
    if not request.user.is_authenticated:
        return redirect('/admin/')

    items = Cart.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in items)

    return render(request, 'cart.html', {'items': items, 'total': total})


def remove_from_cart(request, id):
    item = Cart.objects.get(id=id)
    item.delete()
    return redirect('/cart/')


def checkout(request):
    if not request.user.is_authenticated:
        return redirect('/admin/')

    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items:
        return redirect('/cart/')

    total = sum(item.product.price * item.quantity for item in cart_items)

    order = Order.objects.create(
        user=request.user,
        total_amount=total
    )

    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity
        )

    cart_items.delete()

    return render(request, 'success.html', {'order': order})


# ✅ NEW CONTACT VIEW
def contact_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        return redirect('/')

    return render(request, 'contact.html')