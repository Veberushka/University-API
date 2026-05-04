# University API
REST API для управления студентами и дисциплинами университета, построенный на FastAPI и SQLAlchemy.

## Описание:
University API предоставляет интерфейс для работы с базой данных университета..
Возможности:
-Управление дисциплинами
-Получение информации о студентах

## Технологический стек:

- **FastAPI** - веб-фреймворк
- **SQLAlchemy 2.0** + asyncpg - асинхронная работа с PostgreSQL
- **Pydantic** - валидация данных
- **Alembic** - миграции базы данных

### Необходимые требования:

- Python 3.10+
- PostgreSQL 14+
- pip

### Запуск:
1. Создание виртуального окружения и установка необходимых библиотек
python -m venv venv       # Создание Виртуального окружения

source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r req.txt    # Установка библиотек

2. Настройка базы данных PostgreSQL

psql -U postgres          # Подключение к PostgreSQL

CREATE DATABASE university_db; # Создание базы данных

\l                        # Проверка наличия базы данных university_db

\q                        # Выход из PostgreSQL

3. Создание .env для Доступа к базе данных

Необходимые параметры, которые нужно задать для подключения

DB_HOST=localhost
DB_PORT=5432
DB_NAME=university_db
DB_USER=postgres
DB_PASSWORD=ваш_пароль_от_postgres

4. Применение миграций

alembic upgrade head      # Применение миграций

5. Запуск проекта

Запуск проекта происходит из файла app.main.py

Приложение будет доступно по адресу: http://localhost:8000