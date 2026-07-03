from django.core.management.base import BaseCommand
from apps.users.models import User
from apps.permissions.models import (
    Role, Resource, Action, Permission,
    RolePermission, UserRole
)


class Command(BaseCommand):
    help = 'Загрузка начальных данных (роли, ресурсы, тестовые пользователи)'

    def handle(self, *args, **options):
        admin_role, _ = Role.objects.get_or_create(
            name='admin',
            defaults={'description': 'Администратор системы'}
        )
        manager_role, _ = Role.objects.get_or_create(
            name='manager',
            defaults={'description': 'Менеджер'}
        )
        user_role, _ = Role.objects.get_or_create(
            name='user',
            defaults={'description': 'Обычный пользователь'}
        )
        self.stdout.write(self.style.SUCCESS('Роли созданы'))

        resource_res, _ = Resource.objects.get_or_create(
            name='resource',
            defaults={'description': 'Ресурсы системы'}
        )
        user_res, _ = Resource.objects.get_or_create(
            name='user',
            defaults={'description': 'Пользователи'}
        )
        self.stdout.write(self.style.SUCCESS('Ресурсы созданы'))

        read_action, _ = Action.objects.get_or_create(
            name='read',
            defaults={'description': 'Чтение'}
        )
        create_action, _ = Action.objects.get_or_create(
            name='create',
            defaults={'description': 'Создание'}
        )
        update_action, _ = Action.objects.get_or_create(
            name='update',
            defaults={'description': 'Обновление'}
        )
        delete_action, _ = Action.objects.get_or_create(
            name='delete',
            defaults={'description': 'Удаление'}
        )
        self.stdout.write(self.style.SUCCESS('Действия созданы'))

        resource_read, _ = Permission.objects.get_or_create(
            resource=resource_res, action=read_action
        )
        resource_create, _ = Permission.objects.get_or_create(
            resource=resource_res, action=create_action
        )
        resource_update, _ = Permission.objects.get_or_create(
            resource=resource_res, action=update_action
        )
        resource_delete, _ = Permission.objects.get_or_create(
            resource=resource_res, action=delete_action
        )
        user_read, _ = Permission.objects.get_or_create(
            resource=user_res, action=read_action
        )
        self.stdout.write(self.style.SUCCESS('Права доступа созданы'))

        RolePermission.objects.get_or_create(role=admin_role, permission=resource_read)
        RolePermission.objects.get_or_create(role=admin_role, permission=resource_create)
        RolePermission.objects.get_or_create(role=admin_role, permission=resource_update)
        RolePermission.objects.get_or_create(role=admin_role, permission=resource_delete)
        RolePermission.objects.get_or_create(role=admin_role, permission=user_read)

        RolePermission.objects.get_or_create(role=manager_role, permission=resource_read)
        RolePermission.objects.get_or_create(role=manager_role, permission=resource_create)
        RolePermission.objects.get_or_create(role=manager_role, permission=resource_update)
        RolePermission.objects.get_or_create(role=manager_role, permission=user_read)

        RolePermission.objects.get_or_create(role=user_role, permission=resource_read)
        RolePermission.objects.get_or_create(role=user_role, permission=user_read)
        self.stdout.write(self.style.SUCCESS('Права назначены ролям'))

        admin_user = User.objects.filter(email='admin@example.com').first()
        if not admin_user:
            admin_user = User.objects.create_superuser(
                email='admin@example.com',
                password='admin123',
                first_name='Админ',
                last_name='Системы'
            )
        UserRole.objects.get_or_create(user=admin_user, role=admin_role)

        manager_user = User.objects.filter(email='manager@example.com').first()
        if not manager_user:
            manager_user = User.objects.create_user(
                email='manager@example.com',
                password='manager123',
                first_name='Иван',
                last_name='Менеджеров',
                middle_name='Петрович'
            )
        UserRole.objects.get_or_create(user=manager_user, role=manager_role)

        regular_user = User.objects.filter(email='user@example.com').first()
        if not regular_user:
            regular_user = User.objects.create_user(
                email='user@example.com',
                password='user123',
                first_name='Петр',
                last_name='Пользователей'
            )
        UserRole.objects.get_or_create(user=regular_user, role=user_role)

        self.stdout.write(self.style.SUCCESS('Тестовые пользователи созданы'))
        self.stdout.write(self.style.SUCCESS('\n=== Тестовые данные загружены ==='))
        self.stdout.write(f'Admin:    admin@example.com / admin123')
        self.stdout.write(f'Manager:  manager@example.com / manager123')
        self.stdout.write(f'User:     user@example.com / user123')
