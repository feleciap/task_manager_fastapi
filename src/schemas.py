
from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional
import uuid


class Status(str, Enum):
    created = "created"
    in_progress = "in_progress"
    done = "done"


class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=2000)
    status: Status = Status.created


class TaskCreate(TaskBase):
    pass


class TaskUpdateStatus(BaseModel):
    status: Status 


class TaskRead(BaseModel):
    id: str
    title: str
    description: str | None
    status: Status

    model_config = {
        "from_attributes": True
    }

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[Status] = None
