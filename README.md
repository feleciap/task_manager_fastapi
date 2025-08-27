#  Task Manager API

REST API для управления задачами, написанный на **FastAPI** и **SQLAlchemy**.  
Поддерживает CRUD-операции, изменение статусов задач и фильтрацию.

---

##  Возможности

-  Создание задачи  
-  Получение информации о задаче по `id`  
-  Обновление статуса задачи  
-  Удаление задачи  
-  Получение списка задач с фильтрацией по статусу  

---

##  Технологии

- [FastAPI](https://fastapi.tiangolo.com/) — backend-фреймворк  
- [SQLAlchemy](https://www.sqlalchemy.org/) — работа с БД  
- [SQLite](https://www.sqlite.org/) (по умолчанию)  
- [Pytest](https://docs.pytest.org/) — тестирование  

---

##  Установка и запуск

### 1. Клонируй репозиторий
```bash
git clone git@github.com:feleciap/task_manager_fastapi.git
cd task_manager_fastapi
```

### 2. Создай виртуальное окружение

```
python -m venv venv
source venv/bin/activate   # для Linux/Mac
venv\Scripts\activate      # для Windows
```

### 3. Установи зависимости

```
pip install -r requirements.txt
```

### 4. Запусти сервер

```
uvicorn src.main:app --reload
```

API будет доступен по адресу:
`http://127.0.0.1:8000`

Документация OpenAPI:
`http://127.0.0.1:8000/docs`

## Тестирование

 Для запуска тестов используй:

```
pytest -v
```

## Примеры запросов
Создание задачи

```
curl -X POST "http://127.0.0.1:8000/tasks/" \
     -H "Content-Type: application/json" \
     -d '{"title": "Test Task", "description": "My description"}'
``` 

Обновление статуса

```
curl -X PUT "http://127.0.0.1:8000/tasks/1/status?status=in_progress"
```

Фильтрация по статусу

```
curl "http://127.0.0.1:8000/tasks/?status=created"
```

## Структура проекта

task_manager_fastapi/

│── src/  
│   ├── main.py         
│   ├── models.py       
│   ├── schemas.py       
│   ├── database.py     
│   └── crud.py        
│
│── tests/              
│   └── test_tasks.py  
│── requirements.txt   
│── README.md
