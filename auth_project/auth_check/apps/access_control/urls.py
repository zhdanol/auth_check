from django.urls import path
from .views import (
    RoleListView, BusinessElementListView,
    AccessRoleRuleListView, UserRoleListView
)

urlpatterns = [
    path('roles/', RoleListView.as_view(), name='role'),
    path('element/', BusinessElementListView.as_view(), name='elements'),
    path('rules/', AccessRoleRuleListView.as_view(), name='rules'),
    path('user-roles/', UserRoleListView.as_view(), name='user-roles'),
]
