from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from .models import User, Session
from .serializers import (
    UserRegistrationSerializer,
    UserProfileSerializer,
    UserUpdateSerializer,
    LoginSerializer,
)

from django.conf import settings

class RegisterView(APIView):
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'message': 'User registered successfully',
                'user': UserProfileSerializer(user).data
            },status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']
            
            try:
                user = User.objects.get(email=email, is_active=True)
                if user.check_password(password):
                    token = user.generate_jwt_token()
                    expires_at = datetime.now() + settings.JWT_EXPIRATION_DELTA
                    session = Session.objects.create(
                        user=user, token=token, expires_at=expires_at
                    )
                    
                    response = Response({
                        'message': 'Login successful',
                        'token': token,
                        'user': UserProfileSerializer(user).data
                    }, status=status.HTTP_200_OK)
                    
                    response.set_cookie(
                        'session_token', token, httponly=True,
                        samesite='Lax', max_age=settings.JWT_EXPIRATION_DELTA.total_seconds()
                    )
                    return response
                return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
            except User.DoesNotExist:
                return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    def post(self, request):
        if hasattr(request, 'session_obj') and request.session_obj:
            request.session_obj.is_active = False
            request.session_obj.save()
        
        response = Response({'message': 'Logout succesful'}, status=status.HTTP_200_OK)
        response.delete_cookie('session_token')
        return response

class ProfileView(APIView):
    def get(self, request):
        if not request.user:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(UserProfileSerializer(request.user).data)
    
    def put(self, request):
        if not request.user:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        serializer = UserUpdateSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeleteAccountView(APIView):
    def delete(self, request):
        if not request.user:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        request.user.is_active = False
        request.user.save()
        
        if hasattr(request, 'session_obj') and request.session_obj:
            request.session_obj.is_active = False
            request.session_obj.save()
        
        response = Response({'message': 'Account deleted'}, status=status.HTTP_200_OK)
        response.delete_cookie('session_token')
        return response
        
# Create your views here.
