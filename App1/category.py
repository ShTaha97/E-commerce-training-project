from django.shortcuts import render, get_object_or_404
from .models import *
from .serializers import CategorySerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.generics import ListAPIView
from .pagination import CustomPageNumberPagination
from .filters import CategoreyFilter
 



class Categories(APIView):
    permission_classes = [AllowAny]
    
    
    def get(self, request):
        category = Category.objects.all()
        categories = category.order_by('-created_dt')
        data = CategorySerializer(categories, many=True).data
        return Response(data)
    
    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response (serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class CatDetail(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    
    def get(self, request, cat_id):
        try:
            category = Category.objects.get(pk=cat_id)
        except Category.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(category)
        return Response(serializer.data)
    
    def put(self, request, cat_id):
        try:
            category = Category.objects.get(pk=cat_id)
        except Category.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response (serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, cat_id):
        try:
            category = Category.objects.get(pk=cat_id)
        except Category.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class CategoreySearch(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filterset_class = CategoreyFilter
    pagination_class = CustomPageNumberPagination
    ordering_fields = ['created_dt', 'name1']
    ordering = ['name1']