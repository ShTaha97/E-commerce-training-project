from django.shortcuts import render
from .models import *
from .serializers import BrandSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.generics import ListAPIView
from .pagination import CustomPageNumberPagination
from .filters import BrandFilter



class Brands(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        brand = Brand.objects.all()
        data = BrandSerializer(brand, many=True).data
        return Response(data)
    
    def post(self, request):
        serializer = BrandSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response (serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
class BraDetail(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    
    def get(self, request, bra_id):
        try:
            brand = Brand.objects.get(pk=bra_id)
        except Brand.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        serializer = BrandSerializer(brand)
        return Response(serializer.data)
    
    def put(self, request, bra_id):
        try:
            brand = Brand.objects.get(pk=bra_id)
        except Brand.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        
        serializer = BrandSerializer(brand, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response (serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, bra_id):
        try:
            brand = Brand.objects.get(pk=bra_id)
        except Brand.DoesNotExist:
            return Response (status=status.HTTP_404_NOT_FOUND)
        
        brand.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class BrandSearch(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    filterset_class = BrandFilter
    pagination_class = CustomPageNumberPagination
    ordering_fields = ['created_dt', 'name1']
    ordering = ['name1']