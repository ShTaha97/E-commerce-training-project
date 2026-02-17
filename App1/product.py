from django.shortcuts import render
from .models import *
from .serializers import ProductSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from .filters import ProductFilter
from .pagination import CustomPageNumberPagination
from rest_framework.generics import ListAPIView





class Products(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        product = Product.objects.all()
        data = ProductSerializer(product, many=True).data
        return Response(data)
    
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response (serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class ProDetail(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    
    def get(self, request, por_id):
        try:
            product = Product.objects.get(pk=por_id)
        except Product.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(product)
        return Response(serializer.data)
    
    def put(self, request, por_id):
        try:
            product = Product.objects.get(pk=por_id)
        except Product.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response (serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, por_id):
        try:
            product = Product.objects.get(pk=por_id)
        except Product.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

class ProductSearch(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filterset_class = ProductFilter
    pagination_class = CustomPageNumberPagination
    ordering_fields = ['created_dt', 'name1']
    ordering = ['name1']
    
    