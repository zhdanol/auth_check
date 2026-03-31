from rest_framework import permissions
from .models import UserRole, AccessRoleRule, BusinessElement

class ResourcePermission(permissions.BasePermission):
    def __init__(self, resource_name, action):
        self.resource_name = resource_name
        self.action = action
        
    def has_permission(self, request, view):
        if not request.user or not request.user.is_active:
            return False
        if request.user.is_superuser:
            return True
        try:
            element = BusinessElement.objects.get(resource_name=self.resource_name)
        except BusinessElement.DoesNotExist:
            return False
        
        user_roles = UserRole.objects.filter(user=request.user).select_related('role')
        
        for user_role in user_roles:
            try:
                rule = AccessRoleRule.objects.get(role=user_role.role, element=element)
                
                if self.action == 'read':
                    if rule.read_permission or rule.read_all_permission:
                        return True
                elif self.action == 'create' and rule.create_permission:
                    return True
                elif self.action == 'update':
                    if rule.update_permission or rule.update_all_permission:
                        return True
                elif self.action == 'delete':
                    if rule.delete_permission or rule.delete_all_permission:
                        return True
            except AccessRoleRule.DoesNotExist:
                continue
        return False
    
class CanReadResource(ResourcePermission):
    def __init__(self, resource_name):
        super().__init__(resource_name, 'read')

class CanCreateResource(ResourcePermission):
    def __init__(self, resource_name):
        super().__init__(resource_name, 'create')

class CanUpdateResource(ResourcePermission):
    def __init__(self, resource_name):
        super().__init__(resource_name, 'update')

class CanDeleteResource(ResourcePermission):
    def __init__(self, resource_name):
        super().__init__(resource_name, 'delete')