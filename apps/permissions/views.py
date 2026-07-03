from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Role, Resource, Action, Permission, RolePermission, UserRole
from .serializers import (
    RoleSerializer,
    ResourceSerializer,
    ActionSerializer,
    PermissionSerializer,
    RolePermissionSerializer,
    UserRoleSerializer
)
from .utils import check_permission, get_user_permissions, get_user_roles


class IsAdminOrSuperuser(IsAuthenticated):
    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False
        
        if request.user.is_superuser:
            return True
        
        user_roles = get_user_roles(request.user)
        return 'admin' in user_roles


class AdminRoleListView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def get(self, request):
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminRoleDetailView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def get(self, request, role_id):
        try:
            role = Role.objects.get(id=role_id)
        except Role.DoesNotExist:
            return Response({'error': 'Роль не найдена'}, status=status.HTTP_404_NOT_FOUND)
        serializer = RoleSerializer(role)
        return Response(serializer.data)

    def put(self, request, role_id):
        try:
            role = Role.objects.get(id=role_id)
        except Role.DoesNotExist:
            return Response({'error': 'Роль не найдена'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = RoleSerializer(role, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, role_id):
        try:
            role = Role.objects.get(id=role_id)
        except Role.DoesNotExist:
            return Response({'error': 'Роль не найдена'}, status=status.HTTP_404_NOT_FOUND)
        role.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AdminResourceListView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def get(self, request):
        resources = Resource.objects.all()
        serializer = ResourceSerializer(resources, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ResourceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminResourceDetailView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def put(self, request, resource_id):
        try:
            resource = Resource.objects.get(id=resource_id)
        except Resource.DoesNotExist:
            return Response({'error': 'Ресурс не найден'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = ResourceSerializer(resource, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, resource_id):
        try:
            resource = Resource.objects.get(id=resource_id)
        except Resource.DoesNotExist:
            return Response({'error': 'Ресурс не найден'}, status=status.HTTP_404_NOT_FOUND)
        resource.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AdminActionListView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def get(self, request):
        actions = Action.objects.all()
        serializer = ActionSerializer(actions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ActionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminPermissionListView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def get(self, request):
        permissions = Permission.objects.select_related('resource', 'action').all()
        serializer = PermissionSerializer(permissions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PermissionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminPermissionDetailView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def delete(self, request, permission_id):
        try:
            permission = Permission.objects.get(id=permission_id)
        except Permission.DoesNotExist:
            return Response({'error': 'Право не найдено'}, status=status.HTTP_404_NOT_FOUND)
        permission.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AdminRolePermissionListView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def get(self, request):
        role_perms = RolePermission.objects.select_related('role', 'permission').all()
        serializer = RolePermissionSerializer(role_perms, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = RolePermissionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminRolePermissionDetailView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def delete(self, request, assignment_id):
        try:
            assignment = RolePermission.objects.get(id=assignment_id)
        except RolePermission.DoesNotExist:
            return Response({'error': 'Назначение не найдено'}, status=status.HTTP_404_NOT_FOUND)
        assignment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AdminUserRoleListView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def get(self, request):
        user_roles = UserRole.objects.select_related('user', 'role').all()
        serializer = UserRoleSerializer(user_roles, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = UserRoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminUserRoleDetailView(APIView):
    permission_classes = [IsAdminOrSuperuser]

    def delete(self, request, assignment_id):
        try:
            assignment = UserRole.objects.get(id=assignment_id)
        except UserRole.DoesNotExist:
            return Response({'error': 'Назначение не найдено'}, status=status.HTTP_404_NOT_FOUND)
        assignment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MyPermissionsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            'roles': list(get_user_roles(request.user)),
            'permissions': list(get_user_permissions(request.user)),
        })
