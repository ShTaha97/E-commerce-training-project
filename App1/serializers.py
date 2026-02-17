from enum import unique
from wsgiref.validate import validator
from .models import *
from rest_framework.serializers import ModelSerializer
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import authenticate
from rest_framework import serializers 
from django.utils.crypto import get_random_string 
from django.utils import timezone
from rest_framework.validators import UniqueValidator

class CategorySerializer(ModelSerializer):
	class Meta:
		model = Category
		fields = '__all__'

class BrandSerializer(ModelSerializer):
	class Meta:
		model = Brand
		fields = '__all__'

class ProductSerializer(ModelSerializer):
    category = CategorySerializer(read_only=True)
    brand = BrandSerializer(read_only=True)    
    class Meta:        
        model = Product		
        fields = '__all__'

    def validate_price(self, value):
        if value <=0:
            raise serializers.ValidationError('Price must be greater than 0.')
        return value
    
class CartItemSerializer(serializers.ModelSerializer):  
    class Meta:  
        model = CartItem  
        fields = ['id', 'product', 'quantity']  

class CartSerializer(serializers.ModelSerializer):  
    items = CartItemSerializer(many=True)  

    class Meta:  
        model = Cart  
        fields = ['id', 'user', 'items']  

    def create(self, validated_data):  
        items_data = validated_data.pop('items', [])  
        cart = Cart.objects.create(**validated_data)  
        for item_data in items_data:  
            CartItem.objects.create(cart=cart, **item_data)  
        return cart  

    def update(self, instance, validated_data):  
        items_data = validated_data.pop('items', None)  
        for attr, value in validated_data.items():  
            setattr(instance, attr, value)  
        instance.save()  
        if items_data is not None:  
            instance.items.all().delete()  
            for item_data in items_data:  
                CartItem.objects.create(cart=instance, **item_data)  
        return instance 

    def add_item(self, cart, product_id, quantity):  
        item, created = CartItem.objects.get_or_create(cart=cart, product_id=product_id)  
        item.update_quantity(quantity)  
        return item  

    def remove_item(self, cart, product_id):  
        CartItem.objects.filter(cart=cart, product_id=product_id).delete()
        
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'phone_number', 'address']
        
class WishlistSerializer(serializers.ModelSerializer):  
    class Meta:  
        model = WishList  
        fields = ['id', 'user', 'product_name'] 

class OrderItemSerializer(serializers.ModelSerializer):  
    class Meta:  
        model = OrderItem  
        fields = ['product', 'quantity']  

class OrderSerializer(serializers.ModelSerializer):  
    items = OrderItemSerializer(many=True)  

    class Meta:  
        model = Order  
        fields = ['items']  

    def create(self, validated_data):  
        items_data = validated_data.pop('items')  
        order = Order.objects.create(**validated_data)  
        total_price = 0        
        for item_data in items_data:  
            product = item_data['product']  
            quantity = item_data['quantity']  
            if product.stock >= quantity:  
                OrderItem.objects.create(order=order, product=product, quantity=quantity, price=product.price)  
                product.stock -= quantity  
                product.save()  
                total_price += product.price * quantity  
            else:  
                raise serializers.ValidationError(f"Insufficient stock for product {product.name1}")  
        order.total_price = total_price  
        order.save()  
        return order      
    
class UserSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True, validators=[UniqueValidator(queryset=CustomUser.objects.all(), message="This email is already registered.")])
    username = serializers.CharField(required=True, validators=[UniqueValidator(queryset=CustomUser.objects.all(), message="This username is already taken.")])
    phone_number = serializers.CharField(required=True, validators=[UniqueValidator(queryset=CustomUser.objects.all(), message="This phone number is already in use.")])
    class Meta:
        model = CustomUser
        fields = ['id', 'first_name', 'last_name', 'username', 'email', 'phone_number', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = CustomUser.objects.create_user(
		    first_name= validated_data['first_name'],
		    last_name= validated_data['last_name'],
		    username= validated_data['username'],
		    email= validated_data['email'],
		    phone_number= validated_data['phone_number'],
		    password= validated_data['password'],
		)
        confirmation_code = get_random_string(length=6, allowed_chars='0123456789')
        user.confirmation_code = confirmation_code
        user.code_expiration_time = timezone.now() + timezone.timedelta(minutes=10)
        user.save()
        return user


class UserLoginSerializer(serializers.Serializer):  
    identifier = serializers.CharField(max_length=150, required=True)  
    password = serializers.CharField(write_only=True, required=True)  

    def validate_identifier(self, value):  
        # This method validates if the identifier is either a valid email or username  
        if '@' in value:  
            try:  
                CustomUser.objects.get(email=value)  
            except CustomUser.DoesNotExist:  
                raise serializers.ValidationError("Invalid username/email or password.")  
        else:  
            if not CustomUser.objects.filter(username=value).exists():  
                raise serializers.ValidationError("Invalid username/email or password.")  
        return value  

    def validate(self, attrs):  
        # Validate that both fields are provided  
        identifier = attrs.get('identifier')  
        password = attrs.get('password')  

        if not identifier or not password:  
            raise serializers.ValidationError("Both fields are required.")  

        return attrs  

    def authenticate(self):  
        identifier = self.validated_data.get('identifier')  
        password = self.validated_data.get('password')  
        
        # Attempt to authenticate the user  
        user = authenticate(username=identifier, password=password)  

        if user is None:  
            raise serializers.ValidationError("Invalid username/email or password.")  
        
        return user  
    
class ConfirmationCodeSerializer(serializers.Serializer):  
    email = serializers.EmailField()  
    code = serializers.CharField(max_length=6) 