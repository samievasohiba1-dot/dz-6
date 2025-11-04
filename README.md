# myproject

Это Django-проект с приложением `main`.

## Возможности
- Главная страница с шаблоном
- Подключён CSS из static
- Модель Settings (title, description, logo)
- Логотип отображается на главной странице

## Установка и запуск
1. Установите зависимости:
```

```pip install django

2. Примените миграции:

```
python manage.py migrate
```

3. Создайте суперпользователя для доступа к admin:
```
python manage.py createsuperuser
```
4. Запустите сервер:
```
python manage.py runserver
```
5. Перейдите на `http://127.0.0.1:8000/` чтобы увидеть главную страницу.
