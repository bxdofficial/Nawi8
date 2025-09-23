# Verso — Django E-commerce Store

Python/Django + Tailwind CSS server-rendered e-commerce site deployable to PythonAnywhere.

## Quick start (local)

- Python 3.11+
- pip install -r requirements.txt
- python manage.py migrate
- python manage.py create_default_admin  # admin/admin123
- python manage.py runserver

## PythonAnywhere deployment

1) Create new Python 3.11 virtualenv.
2) Clone repo and install requirements.
3) Set environment vars (DJANGO_SECRET_KEY, DJANGO_DEBUG=False, DJANGO_ALLOWED_HOSTS=yourdomain.pythonanywhere.com)
4) Run:
   - python manage.py migrate
   - python manage.py collectstatic --noinput
   - python manage.py create_default_admin
5) Configure WSGI app to point to verso.wsgi application and set static/media mappings:
   - static URL /static -> /home/youruser/yourrepo/staticfiles
   - media URL /media -> /home/youruser/yourrepo/media

## Data backup

- python manage.py backup_data
- python manage.py restore_data
