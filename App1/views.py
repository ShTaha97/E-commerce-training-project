from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, viewsets
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny  
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken
from .filters import ProductFilter
from .pagination import CustomPageNumberPagination
from .utilities import transfer_cart_to_user
from django.core.mail import send_mail 
from django.utils import timezone  
# Create your views here.


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class BrandViewSet(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer

class ProductViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filterset_class = ProductFilter
    pagination_class = CustomPageNumberPagination
    ordering_fields = ['created_dt', 'name1']
    ordering = ['name1']


class Signup(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():            
            user = serializer.save()
            self.send_confirmation_email(user.email, user.confirmation_code)
            refresh = RefreshToken.for_user(user)
            transfer_cart_to_user(user, request)
            return Response({
                "refresh": str(refresh),
                "acces": str(refresh.access_token),
                "message": "Registration successful! Please check your email for the confirmation code."
            }, status=status.HTTP_201_CREATED)
        else:  
            print("Serializer validation errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def send_confirmation_email(self, email, code):
        subject = 'Confirm your email address'  
        message = f'Your confirmation code is: {code}'  
        send_mail(subject, message, 'sh.taha1997@gmail.com', [email])
        
class ConfirmEmail(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        email = request.data.get(email)
        code = request.data.get(code)
        
        try:
            user = CustomUser.objects.get(email=email)
            if user.confirmation_code == code:
                if user.code_expiration_time and timezone.now() > user.code_expiration_time:
                    return Response({"error": "Confirmation code has expired."}, status=status.HTTP_400_BAD_REQUEST)
                user.email_verified = True
                user.confirmation_code = ""
                user.code_expiration_time = None
                user.save()
                return Response({"message": "Email confirmed successfully!"}, status=status.HTTP_200_OK)
            else:  
                return Response({"error": "Invalid confirmation code."}, status=status.HTTP_400_BAD_REQUEST)
        except CustomUser.DoesNotExist:  
            return Response({"error": "User with this email does not exist."}, status=status.HTTP_404_NOT_FOUND)
        

class Login(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    
    def post(self, request):

        serializer = UserLoginSerializer(data=request.data)  

        # Validate the input data using the serializer  
        if not serializer.is_valid():  
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  

        # Get validated data  
        user = serializer.authenticate()  

        if user:
            transfer_cart_to_user(user, request)
            user_serializer = UserSerializer(user)  
            response_data = {'user': user_serializer.data}               
            refresh = RefreshToken.for_user(user)
            response_data['refresh'] = str(refresh)
            response_data['access'] = str(refresh.access_token)

            return Response(response_data, status=status.HTTP_200_OK)   

        return Response({"details": "Invalid username/email or password."}, status=status.HTTP_400_BAD_REQUEST)  


class Logout(APIView):  
    authentication_classes = [TokenAuthentication]  
    permission_classes = [IsAuthenticated]  

    def get(self, request):  
        request.user.auth_token.delete()  
        return Response({"message": "logout was successful"})  
    
    
    
    
    
    
    
    
    
