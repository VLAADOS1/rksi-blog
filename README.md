# Блог

Практическая работа №3 по веб-программированию.

Записи видны всем. Чтобы написать пост, нужно войти. Редактировать пост может только его автор.

## Запуск

Нужен Python 3.12. Создайте и активируйте виртуальное окружение.

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/. Для тестовых записей создайте аккаунт администратора командой `python manage.py createsuperuser`, зайдите в `/admin/` и добавьте три публикации.

## На учебном сервере

Создайте проект через `newproject` и скопируйте код в его папку. Сохраните выданный `.env`: в `APP_PORT` укажите первый назначенный порт, в `APP_BIND_IP` поставьте `0.0.0.0`. Укажите новый `DJANGO_SECRET_KEY`, поставьте `DJANGO_DEBUG=False` и `DJANGO_USE_HTTPS=False`. В `DJANGO_ALLOWED_HOSTS` перечислите IP сервера, `localhost` и `127.0.0.1` через запятую. В `DJANGO_CSRF_TRUSTED_ORIGINS` укажите адрес сайта с `http://` и портом.

```sh
docker compose up -d --build
```

Для админки в Docker используйте `docker compose exec web python manage.py createsuperuser`.
