# Сайт компании с новостной лентой

Учебный проект на Django: новости, комментарии, регистрация и админка.

## Запуск

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Сайт: http://127.0.0.1:8000/
Админка: http://127.0.0.1:8000/admin/

Чтобы быстро накидать тестовых новостей и пользователей:
`python manage.py seed` (создаёт admin/admin12345 и user/user12345).
