from django.shortcuts import render, redirect, get_object_or_404
from product .models import Product

def cart_view (request):
    cart = request.session.get ("cart", {})
    products = []
    total=0

    for product_id_str, quantity in cart.items():
        try:
            product_id = int(product_id_str)
            prod = Product.objects.filter(id=product_id).first()
            if not prod:
                continue
        except ValueError:
            continue

        prod.quantity = quantity
        prod.subtotal = prod.price * quantity
        total += prod.subtotal
        products.append(prod)
    return render(request,
    'cart/cart.html',
    {
        'products': products,
        'total': total  
    })
def add_to_cart(request, product_id):
    cart = request.session.get (
        'cart', {}
    )
    product = get_object_or_404(Product, id=product_id)
    if str(product_id) in cart :
        cart[str(product_id)] += 1
    else:
         cart[str(product_id)]= 1
    request.session['cart']=cart
    return redirect (
        'cart:cart_view'
    )

def increase_quantity(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] += 1
    request.session['cart'] = cart
    return redirect(
        'cart:cart_view'
    )

def decrease_quantity(request, product_id):
    cart = request.session.get('cart', {})
    if cart[str(product_id)] > 1:
       cart[str(product_id)] -= 1
    else:
        del cart[str(product_id)]
    request.session['cart'] = cart
    return redirect(
        'cart:cart_view'
    )

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    del cart[str(product_id)] 
    request.session['cart'] = cart
    return redirect(
        'cart:cart_view'
    )
