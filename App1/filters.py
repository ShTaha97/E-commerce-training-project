from .models import *
from django_filters import rest_framework as filters



class ProductFilter(filters.FilterSet):
    name1 = filters.CharFilter(field_name='name1', lookup_expr='icontains', required=False)
    name2 = filters.CharFilter(field_name='name2', lookup_expr='icontains', required=False)
    price = filters.NumericRangeFilter(field_name='price', required=False)
    created_dt = filters.DateFromToRangeFilter(field_name='created_dt', required=False)
    category = filters.ModelChoiceFilter(queryset=Category.objects.all(), required=False)
    brand = filters.ModelChoiceFilter(queryset=Brand.objects.all(), required=False)
    
    
    class Meta:
        model = Product
        fields = ['name1', 'name2', 'price', 'created_dt', 'category', 'brand']
        
class CategoreyFilter(filters.FilterSet):
    name1 = filters.CharFilter(field_name='name1', lookup_expr='icontains', required=False)
    name2 = filters.CharFilter(field_name='name2', lookup_expr='icontains', required=False)
    created_dt = filters.DateFromToRangeFilter(field_name='created_dt', required=False)
    
    
    class Meta:
        model = Category
        fields = ['name1', 'name2', 'created_dt']
        
class BrandFilter(filters.FilterSet):
    name1 = filters.CharFilter(field_name='name1', lookup_expr='icontains', required=False)
    name2 = filters.CharFilter(field_name='name2', lookup_expr='icontains', required=False)
    created_dt = filters.DateFromToRangeFilter(field_name='created_dt', required=False)
    
    class Meta:
        model = Brand
        fields = ['name1', 'name2', 'created_dt']