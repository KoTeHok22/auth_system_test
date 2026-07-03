from rest_framework import serializers
from .models import Role, Resource, Action, Permission, RolePermission, UserRole


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ('id', 'name', 'description', 'created_at')
        read_only_fields = ('id', 'created_at')


class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = ('id', 'name', 'description', 'created_at')
        read_only_fields = ('id', 'created_at')


class ActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Action
        fields = ('id', 'name', 'description', 'created_at')
        read_only_fields = ('id', 'created_at')


class PermissionSerializer(serializers.ModelSerializer):
    resource_name = serializers.ReadOnlyField(source='resource.name')
    action_name = serializers.ReadOnlyField(source='action.name')

    class Meta:
        model = Permission
        fields = ('id', 'resource', 'action', 'resource_name', 'action_name', 'created_at')
        read_only_fields = ('id', 'created_at')


class RolePermissionSerializer(serializers.ModelSerializer):
    permission_display = serializers.ReadOnlyField(source='permission.__str__')

    class Meta:
        model = RolePermission
        fields = ('id', 'role', 'permission', 'permission_display', 'created_at')
        read_only_fields = ('id', 'created_at')


class UserRoleSerializer(serializers.ModelSerializer):
    role_name = serializers.ReadOnlyField(source='role.name')

    class Meta:
        model = UserRole
        fields = ('id', 'user', 'role', 'role_name', 'created_at')
        read_only_fields = ('id', 'created_at')
