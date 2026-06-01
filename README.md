# Учебный Django-проект (3 приложения)

Один репозиторий с тремя приложениями и **общей навигацией** на всех страницах.

| Приложение | URL | Назначение |
|------------|-----|------------|
| **app1_program** | `/app1/` | Я и образовательная программа: модели (я, руководство, сокурсники), форма отзывов, таблицы, фильтр/сортировка отзывов, статистика по оценкам |
| **app2_content_site** | `/app2/` | Сайт с уникальным контентом **каждой страницы в БД**, админка, фильтр/сортировка участников |
| **app3_portfolio** | `/app3/` | Сайт с контентом в моделях (команда, публикации), таблицы, фильтр/сортировка |

Данные контрольной №1 загружаются командой `load_control1` (текст из `app1_program/control1_data.py`, фото из соседнего проекта `django_site/static/img/`).

## Требования

- Python 3.10+

## Установка и запуск

```bash
cd new_django_project
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py load_control1
python manage.py runserver
```

Откройте: http://127.0.0.1:8000/

## Структура

- `config/` — настройки проекта
- `main/` — главная страница
- `app1_program/` — приложение 1
- `app2_content_site/` — приложение 2
- `app3_portfolio/` — приложение 3
- `templates/` — шаблоны (базовый layout и навигация)
- `media/` — загруженные фото (создаётся при загрузке)

## Публикация на GitHub

```bash
git add .
git commit -m "Три учебных Django-приложения с общей навигацией"
git remote add origin https://github.com/<user>/<repo>.git
git branch -M main
git push -u origin main
```

Файл `db.sqlite3` и `media/` в `.gitignore` — на другой машине выполните `migrate` и заново внесите данные (или используйте fixtures).

## Что сдать по заданию

1. **Приложение 1** — таблицы людей, форма отзыва (`/app1/reviews/add/`), список с фильтром (`/app1/reviews/`), статистика (`/app1/reviews/stats/`).
2. **Приложение 2** — страницы из БД (`/app2/`), правка в `/admin/app2_content_site/sitepage/`, участники с фильтром (`/app2/persons/`).
3. **Приложение 3** — главная, участники и публикации с фильтрацией (`/app3/members/`, `/app3/publications/`).
