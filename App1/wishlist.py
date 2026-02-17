from .models import *
from .serializers import *
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated



class WishlistViewSet(viewsets.ModelViewSet):  
    queryset = WishList.objects.all()  
    serializer_class = WishlistSerializer  
    permission_classes = [IsAuthenticated]  

    def get_queryset(self):  
        return self.queryset.filter(user=self.request.user)