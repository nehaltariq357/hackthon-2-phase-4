from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, date
import uuid

# Task model following data model specification
class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    task_id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="users.id")
    title: str
    description: Optional[str] = Field(default=None)
    status: str = Field(default="pending")  # 'pending' or 'completed'
    due_date: Optional[date] = Field(default=None)
    priority: str = Field(default="medium")  # 'low', 'medium', 'high'
    created_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = Field(default=None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if 'status' in kwargs and kwargs['status'] not in ['pending', 'completed']:
            raise ValueError("Status must be either 'pending' or 'completed'")
        if 'priority' in kwargs and kwargs['priority'] not in ['low', 'medium', 'high']:
            raise ValueError("Priority must be one of 'low', 'medium', 'high'")
        if 'due_date' in kwargs and kwargs['due_date'] and 'created_at' in kwargs and kwargs['created_at']:
            if kwargs['due_date'] < kwargs['created_at'].date():
                raise ValueError("Due date cannot be before created date")
        if 'completed_at' in kwargs and kwargs['completed_at'] and 'created_at' in kwargs and kwargs['created_at']:
            if kwargs['completed_at'] < kwargs['created_at']:
                raise ValueError("Completed date cannot be before created date")


class TaskCreate(SQLModel):
    user_id: str
    title: str
    description: Optional[str] = None
    due_date: Optional[date] = None
    priority: Optional[str] = "medium"


class TaskRead(SQLModel):
    task_id: str
    user_id: str
    title: str
    description: Optional[str]
    status: str
    due_date: Optional[date]
    priority: str
    created_at: datetime
    completed_at: Optional[datetime]


class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    due_date: Optional[date] = None
    priority: Optional[str] = None
    completed_at: Optional[datetime] = None