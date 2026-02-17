from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.core.validators import MinValueValidator
# Create your models here.

class CustomUserManager(BaseUserManager):  
    def create_user(self, username, email, password=None, **extra_fields):  
        """Create and return a 'CustomUser' with an email, username, and password."""  
        if not email:  
            raise ValueError('The Email field must be set')  
        if not username:  
            raise ValueError('The Username field must be set')  
        
        email = self.normalize_email(email)  
        user = self.model(username=username, email=email, is_active=True, **extra_fields)  
        user.set_password(password)  # Hash the password  
        user.save(using=self._db)  
        return user  

    def create_superuser(self, username, email, password=None, **extra_fields):  
        """Create and return a superuser with given email and password."""  
        extra_fields.setdefault('is_staff', True)  
        extra_fields.setdefault('is_superuser', True)  

        return self.create_user(username, email, password, **extra_fields)  

class CustomUser(AbstractBaseUser, PermissionsMixin):
    first_name = models.CharField(max_length=30)  
    last_name = models.CharField(max_length=30)  
    username = models.CharField(max_length=150, unique=True)  
    email = models.EmailField(unique=True)  
    phone_number = models.CharField(max_length=15, blank=True, unique=True)  
    email_verified = models.BooleanField(default=False)  
    confirmation_code = models.CharField(max_length=6, blank=True)  
    code_expiration_time = models.DateTimeField(null=True, blank=True)  
    groups = models.ManyToManyField('auth.Group', blank=True)  
    last_login = models.DateTimeField(null=True, blank=True)  
    is_superuser = models.BooleanField(default=False)  
    is_staff = models.BooleanField(default=False)  
    is_active = models.BooleanField(default=True)  
    date_joined = models.DateTimeField(auto_now_add=True)  
    user_permissions = models.ManyToManyField('auth.Permission', blank=True)  

    USERNAME_FIELD = 'email'  # Use email as the unique identifier  
    REQUIRED_FIELDS = ['username']  # Fields required when creating a user  

    objects = CustomUserManager()  

    def __str__(self):  
        return self.email
    
class UserProfile(models.Model):
    user = models.OneToOneField(CustomUser, related_name='profile', on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True)
    address = models.CharField(max_length=255, blank=True)
    
    def __str__(self):
        return self.user.username
    
class WishList(models.Model):
    user = models.OneToOneField(CustomUser, related_name='wish_list', on_delete=models.CASCADE)
    product_name = models.CharField(max_length=255)  

    def __str__(self):  
        return f"{self.product_name} for {self.user.username}" 

class Category(models.Model):
    name1 = models.CharField(max_length=50,unique=True)
    name2 = models.CharField(max_length=50,unique=True)
    description1 = models.CharField(max_length=500)
    description2 = models.CharField(max_length=500)
    created_dt = models.DateTimeField(auto_now_add=True)
    

    
    def __str__(self):
        return self.name1

    def get_prducts_count(self):
        return Product.objects.filter(product__category=self).count()

class Brand(models.Model):
    name1 = models.CharField(max_length=50,unique=True)
    name2 = models.CharField(max_length=50,unique=True)
    description1 = models.CharField(max_length=500)
    description2 = models.CharField(max_length=500)
    created_dt = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name1

    def get_prducts_count(self):
        return Product.objects.filter(product__brand=self).count()



class Product(models.Model):
    name1 = models.CharField(max_length=50,unique=True)
    name2 = models.CharField(max_length=50,unique=True)
    description1 = models.CharField(max_length=500)
    description2 = models.CharField(max_length=500)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    category = models.ForeignKey(Category, related_name='product',on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, related_name='product',on_delete=models.CASCADE)
    created_dt = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name1

class Image(models.Model):
    name = models.CharField(max_length=50)
    category = models.ForeignKey(Category, related_name='image',on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, related_name='image',on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='image',on_delete=models.CASCADE)
    
class Cart(models.Model):  
    user = models.OneToOneField(CustomUser,related_name='cart', on_delete=models.CASCADE, null=True, blank=True)  
    session_id = models.CharField(max_length=255, null=True, blank=True)  # For unauthenticated users  
    created_at = models.DateTimeField(auto_now_add=True)  

class CartItem(models.Model):  
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)  
    product = models.ForeignKey(Product, on_delete=models.CASCADE)  
    quantity = models.PositiveIntegerField(default=1)  

    class Meta:  
        unique_together = ('cart', 'product')  

    def update_quantity(self, quantity):  
        self.quantity += quantity  
        self.save()  

class Order(models.Model):  
    user = models.ForeignKey(CustomUser,related_name='order', on_delete=models.CASCADE)  
    created_at = models.DateTimeField(auto_now_add=True)  
    total_price = models.DecimalField(max_digits=10, decimal_places=2)  
    is_completed = models.BooleanField(default=False)
    
    def __str__(self):  
        return f"Order {self.id} by {self.user.username}" 

class OrderItem(models.Model):  
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)  
    product = models.ForeignKey(Product, on_delete=models.CASCADE)  
    quantity = models.PositiveIntegerField()  
    price = models.DecimalField(max_digits=10, decimal_places=2)  