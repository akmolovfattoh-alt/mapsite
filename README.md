# Карта-навигатор на Django

## Запуск в PyCharm
1. File → Open → выберите папку `mapsite`.
2. Создайте окружение: Settings → Project → Python Interpreter → Add → Virtualenv.
3. В терминале PyCharm:
   ```
   pip install -r requirements.txt
   python manage.py makemigrations maps
   python manage.py migrate
   python manage.py createsuperuser   # для админки /admin/ (по желанию)
   python manage.py runserver
   ```
4. Откройте http://127.0.0.1:8000/

Геолокация в браузере работает на `localhost` и на сайтах с https.

## Что где
- `maps/models.py` — модель отзыва (оценка, текст, фото)
- `maps/views.py` — страница и JSON-API отзывов
- `templates/maps/index.html` — вся карта (Leaflet, поиск, маршруты, светофоры)
- Фото сохраняются в `media/reviews/`, отзывы можно удалять в `/admin/`

## Выкладка на сервер
В `config/settings.py` смените `SECRET_KEY`, поставьте `DEBUG = False`, впишите свой домен в `ALLOWED_HOSTS`.
Затем `python manage.py collectstatic`, запуск через gunicorn + nginx; nginx должен отдавать папку `media/` по адресу `/media/`.
