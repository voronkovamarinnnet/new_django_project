# new_django_project

Новый Django-проект для учебных задач и публикации на GitHub.

## Требования

- Python 3.10+

## Установка и запуск

```bash
cd new_django_project
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

Откройте в браузере: http://127.0.0.1:8000/

## Структура

- `config/` — настройки проекта
- `main/` — основное приложение
- `templates/` — HTML-шаблоны
- `manage.py` — команды Django

## GitHub

```bash
git init
git add .
git commit -m "Initial Django project"
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin master
```
