# Auth System

Система аутентификации и авторизации на Django REST Framework.

## Запуск

```bash
docker-compose up --build
```

Сервер: http://localhost:8000

## Тестовые пользователи

- admin@example.com / admin123
- manager@example.com / manager123
- user@example.com / user123

## API

**Авторизация:** `Authorization: Bearer <token>`

- `POST /api/v1/auth/register/` - регистрация
- `POST /api/v1/auth/login/` - логин
- `GET /api/v1/auth/profile/` - профиль
- `GET /api/v1/resources/` - ресурсы
- `GET /api/v1/admin/roles/` - роли (admin only)

## Технологии

Django + DRF + PostgreSQL + JWT
