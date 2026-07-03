from django.urls import path
from .views import (
    AdminRoleListView, AdminRoleDetailView,
    AdminResourceListView, AdminResourceDetailView,
    AdminActionListView,
    AdminPermissionListView, AdminPermissionDetailView,
    AdminRolePermissionListView, AdminRolePermissionDetailView,
    AdminUserRoleListView, AdminUserRoleDetailView,
    MyPermissionsView,
)

urlpatterns = [
    path('my-permissions/', MyPermissionsView.as_view(), name='my-permissions'),
    
    path('roles/', AdminRoleListView.as_view(), name='admin-role-list'),
    path('roles/<int:role_id>/', AdminRoleDetailView.as_view(), name='admin-role-detail'),
    
    path('resources/', AdminResourceListView.as_view(), name='admin-resource-list'),
    path('resources/<int:resource_id>/', AdminResourceDetailView.as_view(), name='admin-resource-detail'),
    
    path('actions/', AdminActionListView.as_view(), name='admin-action-list'),
    
    path('permissions/', AdminPermissionListView.as_view(), name='admin-permission-list'),
    path('permissions/<int:permission_id>/', AdminPermissionDetailView.as_view(), name='admin-permission-detail'),
    
    path('role-permissions/', AdminRolePermissionListView.as_view(), name='admin-role-perm-list'),
    path('role-permissions/<int:assignment_id>/', AdminRolePermissionDetailView.as_view(), name='admin-role-perm-detail'),
    
    path('user-roles/', AdminUserRoleListView.as_view(), name='admin-user-role-list'),
    path('user-roles/<int:assignment_id>/', AdminUserRoleDetailView.as_view(), name='admin-user-role-detail'),
]
