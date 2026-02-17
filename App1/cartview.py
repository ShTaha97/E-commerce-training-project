from rest_framework import viewsets, status  
from rest_framework.response import Response  
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import * 
from .serializers import * 

class CartViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]
    def get_cart(self):  
        if self.request.user.is_authenticated:  
            return Cart.objects.get_or_create(user=self.request.user)[0]  
        else:  
            cart_id = self.request.session.get('cart_id')  
            if cart_id:  
                return Cart.objects.get(id=cart_id)  
            cart = Cart.objects.create()  
            self.request.session['cart_id'] = cart.id  
            return cart  

    def list(self, request):  
        cart = self.get_cart()  
        serializer = CartSerializer(cart)  
        return Response(serializer.data)  

    def create(self, request):  
        cart = self.get_cart()  
        serializer = CartSerializer(cart, data=request.data)  
        if serializer.is_valid():  
            serializer.save()  
            return Response(serializer.data, status=status.HTTP_201_CREATED)  
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  

    def add_item(self, request, pro_id):  
        cart = self.get_cart()  
        quantity = request.data.get('quantity', 1)  
        item = CartSerializer().add_item(cart, pro_id, quantity)  
        return Response(CartItemSerializer(item).data)  

    def remove_item(self, request, pro_id):  
        cart = self.get_cart()  
        CartSerializer().remove_item(cart, pro_id)  
        return Response(status=status.HTTP_204_NO_CONTENT)  