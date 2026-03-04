# TestTask API

## 🛠 Технологии

- **FastAPI** — современный веб-фреймворк для создания API
- **PostgreSQL** — реляционная база данных
- **SQLAlchemy** — ORM для работы с базой данных
- **Alembic** — инструмент для миграций базы данных
- **Redis** — in-memory хранилище для кэширования
- **Dishka** — DI-контейнер для управления зависимостями
- **Asyncpg** — асинхронный драйвер для PostgreSQL
- **Pydantic** — валидация данных и управление настройками

## 📋 Предварительные требования

- Python 3.12+
- PostgreSQL
- Redis
- Виртуальное окружение (рекомендуется)

## 🚀 Установка и запуск

### 1. Клонирование репозитория
```bash
git clone https://github.com/Kol1n-lang/TestTaskPosts
cd TestTaskPosts
```

### 2. Создание и активация виртуального окружения

```bash
python -m venv .venv
.venv\Scripts\activate
```


### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4. Настройка базы данных
Создайте БД "Posts" чтобы избежать ошибок

#### Настройка подключения

Создайте файл `.env` в корне проекта по примеру .env.example:
```env
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=your-password
DB_NAME=Posts

REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
```

### 5. Применение миграций

```bash
# Применяем миграции для создания таблиц
alembic upgrade head
```

### 6. Запуск приложения

```bash
uvicorn app.main:init_app --reload
```

Приложение будет доступно по адресу: http://127.0.0.1:8000


## 🧪 Тестирование

### Быстрый тест через bash скрипт

```bash
./test.sh
```

## 📁 Структура проекта

```
TestTask/
├── app/
│   ├── api/              # Эндпоинты API
│   ├── core/             # Ядро приложения
│   │   ├── config/       # Настройки
│   │   └── models/       # Модели (SQLAlchemy и Pydantic)
│   ├── dependencies/     # DI контейнеры и провайдеры
│   ├── repositories/     # Репозитории для работы с БД и кэшем
│   └── services/         # Бизнес-логика
├── migrations/           # Миграции Alembic
├── tests/               # Тесты
│   └── integrations.py  # Интеграционный тест
├── .env                 # Переменные окружения
├── alembic.ini         # Конфигурация Alembic
└── requirements.txt    # Зависимости
```

## 🔄 API Endpoints

### Посты

- `POST /api/v1/posts` — создать новый пост
- `GET /api/v1/posts/{post_id}` — получить пост по ID (с кэшированием)
- `DELETE /api/v1/posts/{post_id}` — удалить пост
- `UPDATE /api/v1/posts/{post_id}` — обновить пост
