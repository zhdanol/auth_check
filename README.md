# Система аутентификации и авторизации

## Описание проекта

Backend-приложение с собственной системой аутентификации и авторизации. Реализована полная система управления доступом к ресурсам на основе ролей и правил доступа.

## Технологии

- **Django 4.2.7** - веб-фреймворк
- **Django REST Framework 3.14.0** - создание API
- **PostgreSQL** - база данных
- **JWT** - аутентификация
- **bcrypt** - хеширование паролей


## Схема базы данных для управления доступом

### Таблицы

#### 1. `users`
Хранит информацию о пользователях системы.

#### 2. `sessions`
Управление сессиями пользователей.

#### 3. `roles`
Роли пользователей в системе.

#### 4. `business_elements`
Бизнес-объекты, к которым осуществляется доступ.

#### 5. `access_roles_rules`
Правила доступа для ролей к бизнес-объектам.

#### 6. `user_roles`
Связь пользователей с ролями.


## Установка и запуск

### Клонирование репозитория

```bash
git clone <repository-url>
cd auth_check

- (Для Windows)
python -m venv .venv
.venv\Scripts\activate

pip install -r requirements.txt

CREATE DATABASE auth_db;
CREATE USER postgres WITH PASSWORD 'password';
GRANT ALL PRIVILEGES ON DATABASE auth_db TO postgres;

ОБНОВИТЕ ФАЙЛ .env

DB_NAME=auth_db
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432

python manage.py makemigrations users access_control business
python manage.py migrate

python manage.py createsuperuser

python manage.py runserver

#Запросы

#Регистрация пользователя
curl -X POST http://127.0.0.1:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "Test123456",
    "password_confirm": "Test123456"
  }'
#Вход в систему
curl -X POST http://127.0.0.1:8000/api/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "Test123456"
  }'

#Получение профиля (с токеном)
curl -X GET http://127.0.0.1:8000/api/users/profile/ \
  -H "Authorization: Bearer <your_token>"

#Получение списка продуктов
curl -X GET http://127.0.0.1:8000/api/business/products/ \
  -H "Authorization: Bearer <your_token>"

#Создание продукта
curl -X POST http://127.0.0.1:8000/api/business/products/ \
  -H "Authorization: Bearer <your_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "New Product",
    "price": 299
  }'
#Выход из системы
curl -X POST http://127.0.0.1:8000/api/users/logout/ \
  -H "Authorization: Bearer <your_token>"