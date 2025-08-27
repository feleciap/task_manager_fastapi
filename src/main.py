
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, Annotated
from src.database import Base, engine, get_db
from src import schemas, models, crud

app = FastAPI(title="Task Manager API",
              description="""
    API для управления задачами.

    Возможности:
    - Создание задач
    - Получение списка задач
    - Получить задачу по ID
    - Обновление задач
    - Обновление статус 
    - Удаление задач

    Поддерживаемые статусы:
    - **created**
    - **in_progress**
    - **done**
    """,
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

DB = Annotated[Session, Depends(get_db)]


@app.post("/tasks", 
          response_model=schemas.TaskRead, 
          status_code=201,
          summary="Создать новую задачу",
          response_description="Созданная задача"
        )
def create_task(payload: schemas.TaskCreate, db: DB):
    """
    Создаёт новую задачу с указанными параметрами.

    - **title**: название задачи
    - **description**: описание задачи
    - **status**: статус (по умолчанию `created`)
    """
    task = crud.create_task(db, payload)
    return task


@app.get(
        "/tasks/{task_id}", 
        response_model=schemas.TaskRead,
        summary="Получить задачу по ID",
        response_description="Возвращает задачу по её уникальному идентификатору"
)
def get_task(task_id: str, db: DB):
    """
    Получить задачу по её **UUID**.

    -  **Параметры**:
        - `task_id` (str): UUID задачи
    -  **Возвращает**:
        - объект задачи (`id`, `title`, `description`, `status`)
    -  **Ошибки**:
        - `404`: если задача не найдена
    """
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.get(
        "/tasks", 
        response_model=list[schemas.TaskRead],
        summary="Получить список задач",
        response_description="Список всех задач"        
)
def list_tasks(
    status: Optional[schemas.Status] = Query(default=None), 
    db: DB = None,
):
    """
    Возвращает список всех задач.

    Можно отфильтровать по статусу:
    - `created`
    - `in_progress`
    - `done`
    """
    tasks = crud.list_tasks(db, status=status)
    return tasks


@app.put(
        "/tasks/{task_id}", 
        response_model=schemas.TaskRead,
        summary="Обновить задачу",
        response_description="Обновлённая задача"
)
def update_task(task_id: str, payload: schemas.TaskUpdate, db: DB):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task = crud.update_task(db, task, payload)
    return task


@app.put(
        "/tasks/{task_id}/status", 
        response_model=schemas.TaskRead,
        summary="Обновить статус задачи",
        response_description="Возвращает задачу с обновлённым статусом"
)
def update_task_status(
    task_id: str, 
    db: DB,
    status: schemas.Status = Query(
        ...,
        description="Новый статус задачи: `created`, `in_progress`, `done`"
    ),
):
    """
    Обновить **статус задачи** по её **UUID**.

    -  **Параметры**:
        - `task_id` (str): UUID задачи
        - `status` (enum): Новый статус  
          Возможные значения:  
            * `created` — задача создана  
            * `in_progress` — задача в работе  
            * `done` — задача завершена  
    -  **Возвращает**:
        - объект задачи (`id`, `title`, `description`, `status`) с обновлённым статусом
    -  **Ошибки**:
        - `404`: если задача не найдена  
        - `422`: если передан недопустимый статус
    """
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task = crud.update_task(db, task, status=status)
    return task


@app.delete(
        "/tasks/{task_id}", 
        status_code=204,
        summary="Удалить задачу",
        response_description="Задача успешно удалена"
)
def delete_task(task_id: str, db: DB):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    crud.delete_task(db, task)
    return None
