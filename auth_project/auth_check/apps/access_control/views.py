from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Role, BusinessElement, AccessRoleRule, UserRole
from .serializers import (
    RoleSerializer, BusinessElementSerializer,
    AccessRoleRuleSerializer, UserRoleSerializer
)
from apps.users.permissions import IsAdminUser

class RoleListView(APIView):
    def get(self, request):
        if not request.user or not (request.user.is_superuser or IsAdminUser().has_permission(request, self)):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        roles = Role.objects.all()
        return Response(RoleSerializer(roles, many=True).data)
    
    def post(self, request):
        if not request.user or not (request.user.is_superuser or IsAdminUser().has_permission(request, self)):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class BusinessElementListView(APIView):
    def get(self, request):
        if not request.user or not (request.user.is_superuser or IsAdminUser().has_permission(request, self)):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        elements = BusinessElement.objects.all()
        return Response(BusinessElementListView(elements, many=True).data)
    
    def post(self, request):
        if not request.user or not (request.user.is_superuser or IsAdminUser().has_permission(request, self)):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        serializer = BusinessElementSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AccessRoleRuleListView(APIView):
    def get(self, request):
        if not request.user or not (request.user.is_superuser or IsAdminUser().has_permission(request, self)):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        rules = AccessRoleRule.objects.select_related('role', 'element').all()
        return Response(AccessRoleRuleSerializer(rules, many=True).data)
    
    def post(self, request):
        if not request.user or not (request.user.is_superuser or IsAdminUser().has_permission(request, self)):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        serializer = AccessRoleRuleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_401_UNAUTHORIZED)

class UserRoleListView(APIView):
    def get(self, request):
        if not request.user or not (request.user.is_superuser or IsAdminUser().has_permission(request, self)):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        user_roles = UserRole.objects.select_related('user', 'role').all()
        return Response(UserRoleSerializer(user_roles, many=True).data)
    
    def post(self, request):
        if not request.user or not (request.user.is_superuser or IsAdminUser().has_permission(request, self)):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        serializer = UserRoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Create your views here.
