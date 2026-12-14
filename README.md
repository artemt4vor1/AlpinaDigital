AlpinaDigital

Описание проекта

Django-приложение для создания и управления GPT-ботами, сценариями и шагами сценариев.

Технологии

- Python
- Django
- Django REST Framework
- SQLite
- OpenAI API

Структура проекта

- "config/" — настройки Django-проекта.
- "bots/" — приложение для работы с ботами, сценариями и настройками.
- "bots/models.py" — модели базы данных.
- "bots/serializers.py" — сериализаторы Django REST Framework.
- "bots/views.py" — API-представления.
- "bots/urls.py" — маршруты API.
- "bots/services.py" — обработка запросов к GPT.
- "bots/admin.py" — регистрация моделей в Django Admin.
- "requirements.in" — основные зависимости проекта.
- "requirements.txt" — полный список установленных зависимостей.
- ".gitignore" — исключения для Git.

Установка и запуск

1. Установить зависимости:
   
   pip install -r requirements.txt

2. Выполнить миграции:
   
   python manage.py migrate

3. Запустить сервер:
   
   python manage.py runserver

4. Открыть API:
   
   "http://127.0.0.1:8000/api/v1/"

5. Открыть панель администратора:
   
   "http://127.0.0.1:8000/admin/"

API

Основные маршруты:

- "/api/v1/bots/" — управление ботами.
- "/api/v1/scenarios/" — управление сценариями.
- "/api/v1/scenarios/<scenario_id>/steps/" — управление шагами сценария.
- "/api/v1/bots/<id>/generate-response/" — тестирование генерации ответа GPT.

Текущий статус GPT

Генерация ответов реализована в тестовом режиме с имитацией ответа GPT API. Для полноценной работы требуется подключение настоящего API-ключа.

Администрирование

Управление моделями доступно через Django Admin.