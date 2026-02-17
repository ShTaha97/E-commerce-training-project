from .models import *
from .serializers import *
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated



class UserProfileViewSet(viewsets.ModelViewSet):  
    queryset = UserProfile.objects.all()  
    serializer_class = UserProfileSerializer  
    permission_classes = [IsAuthenticated]  

    def get_queryset(self):  
        return self.queryset.filter(user=self.request.user)  

    def partial_update(self, request, *args, **kwargs):  
        user_profile = self.get_object()  
        user_data = request.data.copy()  
        
        # Update user's address and phone_number  
        user_profile.address = user_data.get('address', user_profile.address)  
        user_profile.phone_number = user_data.get('phone_number', user_profile.phone_number)  

        # Allow user to update their email address  
        if 'email' in user_data:  
            user_profile.user.email = user_data['email']  # Update the user's email  
            user_profile.user.save()  # Save the changes to the User model  

        # Handle password change  
        if 'password' in user_data:  
            request.user.set_password(user_data['password'])  
            request.user.save()  

        user_profile.save()  # Save the UserProfile changes  
        serializer = self.get_serializer(user_profile)  
        return Response(serializer.data)  