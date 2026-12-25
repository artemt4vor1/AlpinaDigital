AlpinaDigital

Django-приложение для создания и управления GPT-ботами, сценариями и шагами сценариев.

Технологии

- Python 3.14
- Django 6.1
- Django REST Framework
- PostgreSQL 17
- Gunicorn
- Nginx
- Docker
- Docker Compose
- GitHub Actions
- GitHub Container Registry (GHCR)

Структура проекта

- "config/" — настройки Django-проекта.
- "bots/" — приложение для работы с ботами и сценариями.
- "nginx/" — конфигурация Nginx.
- "Dockerfile" — сборка Docker-образа приложения.
- "docker-compose.yml" — конфигурация контейнеров.
- ".github/workflows/ci.yml" — автоматизация тестирования и публикации Docker-образа.
- "requirements.txt" — зависимости проекта.
- ".env" — переменные окружения (не хранится в Git).

Запуск проекта через Docker

Требования

- Docker Desktop
- Docker Compose

1. Настройка переменных окружения

Создать файл ".env" в корне проекта:

DB_PASSWORD=your_database_password
SECRET_KEY=your_django_secret_key

2. Сборка и запуск контейнеров

docker compose up -d --build

3. Выполнение миграций

docker compose exec web python manage.py migrate

4. Сбор статических файлов

docker compose exec web python manage.py collectstatic --noinput

5. Создание администратора

docker compose exec web python manage.py createsuperuser

Приложение доступно по адресу:

- Главная страница: http://localhost/
- Django Admin: http://localhost/admin/
- API: http://localhost/api/v1/

Docker Compose

Проект запускается с использованием трёх сервисов:

- "web" — Django-приложение с Gunicorn.
- "db" — база данных PostgreSQL.
- "nginx" — веб-сервер и проксирование запросов к Django.

Статические файлы Django обслуживаются через Nginx.

API

Основные маршруты:

- "/api/v1/bots/" — управление ботами.
- "/api/v1/scenarios/" — управление сценариями.
- "/api/v1/scenarios/<scenario_id>/steps/" — управление шагами сценария.
- "/api/v1/bots/<id>/generate-response/" — тестирование генерации ответа GPT.

CI/CD

Для автоматизации используется GitHub Actions.

При отправке изменений в ветку "master" выполняются:

1. Установка зависимостей Python.
2. Запуск Flake8.
3. Запуск автоматических тестов с PostgreSQL.
4. Сборка Docker-образа.
5. Публикация Docker-образа в GitHub Container Registry.

Docker-образ публикуется по адресу:

"ghcr.io/artemt4vor1/alpinadigital:latest"

Workflow находится в ".github/workflows/ci.yml".

Текущий статус развёртывания

- Docker-окружение настроено и проверено локально.
- Django, PostgreSQL и Nginx успешно запускаются через Docker Compose.
- Приложение доступно через Nginx.
- Автоматическое тестирование настроено.
- Docker-образ успешно собирается и публикуется в GHCR.
- Развёртывание на удалённом VPS и автоматический деплой через SSH пока не настроены.

Текущий статус GPT

Генерация ответов реализована в тестовом режиме с имитацией ответа GPT API. Для полноценной работы требуется подключение настоящего API-ключа.

Администрирование

Управление моделями доступно через Django Admin.