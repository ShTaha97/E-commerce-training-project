from .models import Cart


def transfer_cart_to_user(user, request):  
    session_cart_id = request.session.get('cart_id')  
    if session_cart_id:  
        # Retrieve the session-based cart  
        cart = Cart.objects.filter(id=session_cart_id).first()  
        if cart:  
            # Associate the cart with the authenticated user  
            cart.user = user  
            cart.save()  
            # Optionally, you can delete the session cart data  
            del request.session['cart_id'] 