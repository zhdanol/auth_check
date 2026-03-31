from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.access_control.permissions import CanReadResource, CanCreateResource
from apps.access_control.models import UserRole, AccessRoleRule, BusinessElement

class ProductListView(APIView):
    permission_classes = [CanReadResource('products')]
    
    def get(self, request):
        if not request.user:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        if not self.permission_classes[0]().has_permission(request, self):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        
        mock_products = [
            {'id': 1, 'name': 'Product 1', 'price': 100, 'owner_id': 1},
            {'id': 2, 'name': 'Product 2', 'price': 200, 'owner_id': 2},
            {'id': 3, 'name': 'Product 3', 'price': 150, 'owner_id': 1},
        ]
        
        try:
            element = BusinessElement.objects.get(resource_name='products')
            user_roles = UserRole.objects.filter(user=request.user)
            for user_role in user_roles:
                rule = AccessRoleRule.objects.get(role=user_role.role, element=element)
                if rule.read_all_permission:
                    return Response(mock_products)
        
        except:
            pass
        
        filtered = [p for p in mock_products if p['owner_id'] == request.user.id]
        return Response(filtered)
    
    def post(self, request):
        if not request.user:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        if not CanCreateResource('products')().has_permission(request, self):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        return Response({'message': 'Product created'}, status=status.HTTP_201_CREATED)

class OrderListView(APIView):
    permission_classes = [CanReadResource('orders')]
    
    def get(self, request):
        if not request.user:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        if not self.permission_classes[0]().has_permission(request, self):
            return Response({'error': 'Forbidden'}, status=status.HTTP_403_FORBIDDEN)
        
        mock_orders = [
            {'id': 1, 'total': 500, 'user_id': 1, 'status': 'pending'},
            {'id': 2, 'total': 300, 'user_id': 2, 'status': 'completed'},
            {'id': 3, 'total': 700, 'user_id': 1, 'status': 'pending'},
        ]
        
        try:
            element = BusinessElement.objects.get(resource_name='orders')
            user_roles = UserRole.objects.filter(user=request.user)
            for user_role in user_roles:
                rule = AccessRoleRule.objects.get(role=user_role.role, element=element)
                if rule.read_all_permission:
                    return Response(mock_orders)
        except:
            pass
        
        filtered = [o for o in mock_orders if o['user_id'] == request.user.id]
        return Response(filtered)