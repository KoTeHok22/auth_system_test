from .models import Role, UserRole, RolePermission, Resource, Action, Permission


def check_permission(user, resource_name, action_name):
    if not user.is_active:
        return False
    
    if user.is_superuser or user.is_staff:
        return True
    
    user_roles = UserRole.objects.filter(user=user).values_list('role_id', flat=True)
    
    return RolePermission.objects.filter(
        role_id__in=user_roles,
        permission__resource__name=resource_name,
        permission__action__name=action_name
    ).exists()


def get_user_permissions(user):
    if user.is_superuser:
        all_perms = Permission.objects.select_related('resource', 'action').all()
    else:
        user_roles = UserRole.objects.filter(user=user).values_list('role_id', flat=True)
        all_perms = Permission.objects.filter(
            role_assignments__role_id__in=user_roles
        ).select_related('resource', 'action').distinct()
    
    return {
        f"{p.resource.name}:{p.action.name}"
        for p in all_perms
    }


def get_user_roles(user):
    return UserRole.objects.filter(user=user).values_list('role__name', flat=True)
