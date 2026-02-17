from rest_framework import viewsets 
from rest_framework.response import Response  
from rest_framework.permissions import IsAuthenticated
from .models import * 
from .serializers import * 



class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer  
    permission_classes = [IsAuthenticated]  

    def perform_create(self, serializer):  
        serializer.save(user=self.request.user)
        
class OrderHistoryViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()  
    serializer_class = OrderSerializer  
    permission_classes = [IsAuthenticated]  

    def get_queryset(self):  
        return self.queryset.filter(user=self.request.user)  

    def retrieve(self, request, *args, **kwargs):  
        order = self.get_object()  
        serializer = self.get_serializer(order)  
        return Response(serializer.data)