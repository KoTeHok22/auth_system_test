from django.db import models


class Role(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Название роли')
    description = models.TextField(blank=True, verbose_name='Описание')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
        verbose_name = 'Роль'
        verbose_name_plural = 'Роли'
        ordering = ['name']

    def __str__(self):
        return self.name


class Resource(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Название ресурса')
    description = models.TextField(blank=True, verbose_name='Описание')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
        verbose_name = 'Ресурс'
        verbose_name_plural = 'Ресурсы'
        ordering = ['name']

    def __str__(self):
        return self.name


class Action(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Название действия')
    description = models.TextField(blank=True, verbose_name='Описание')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
        verbose_name = 'Действие'
        verbose_name_plural = 'Действия'
        ordering = ['name']

    def __str__(self):
        return self.name


class Permission(models.Model):
    resource = models.ForeignKey(
        Resource,
        on_delete=models.CASCADE,
        related_name='permissions',
        verbose_name='Ресурс'
    )
    action = models.ForeignKey(
        Action,
        on_delete=models.CASCADE,
        related_name='permissions',
        verbose_name='Действие'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
        verbose_name = 'Право доступа'
        verbose_name_plural = 'Права доступа'
        unique_together = ('resource', 'action')
        ordering = ['resource__name', 'action__name']

    def __str__(self):
        return f"{self.resource.name}:{self.action.name}"


class RolePermission(models.Model):
    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name='role_permissions',
        verbose_name='Роль'
    )
    permission = models.ForeignKey(
        Permission,
        on_delete=models.CASCADE,
        related_name='role_assignments',
        verbose_name='Право доступа'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
        verbose_name = 'Право роли'
        verbose_name_plural = 'Права ролей'
        unique_together = ('role', 'permission')
        ordering = ['role__name', 'permission__resource__name']

    def __str__(self):
        return f"{self.role.name} -> {self.permission}"


class UserRole(models.Model):
    user = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='user_roles',
        verbose_name='Пользователь'
    )
    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name='user_assignments',
        verbose_name='Роль'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    class Meta:
        verbose_name = 'Роль пользователя'
        verbose_name_plural = 'Роли пользователей'
        unique_together = ('user', 'role')
        ordering = ['user__email', 'role__name']

    def __str__(self):
        return f"{self.user.email} -> {self.role.name}"
