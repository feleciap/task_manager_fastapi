from sqlalchemy.orm import Session
from sqlalchemy import select
from src import models, schemas


def create_task(db: Session, data: schemas.TaskCreate) -> models.Task:
    task = models.Task(title=data.title, description=data.description, status=data.status)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: str) -> models.Task | None:
    return db.get(models.Task, task_id)


def list_tasks(db: Session, status: schemas.Status | None = None) -> list[models.Task]:
    stmt = select(models.Task)
    if status:
        stmt = stmt.where(models.Task.status == status)
    return list(db.execute(stmt).scalars().all())


def update_task(
        db: Session, 
        task: models.Task, 
        payload: schemas.TaskUpdateStatus | None = None, 
        status: schemas.Status | None = None
    ):

    if payload:
        for field, value in payload.dict(exclude_unset=True).items():
            setattr(task, field, value)
    if status:
        task.status = status

    db.commit()
    db.refresh(task)
    return task


def update_task_status(db: Session, task, new_status):
    task.status = new_status
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: models.Task) -> None:
    db.delete(task)
    db.commit()
