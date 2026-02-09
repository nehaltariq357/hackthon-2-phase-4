"""
Lightweight MCP-style tools that reuse existing task CRUD logic
These functions call existing task service methods while enforcing user_id consistency
"""
from typing import Optional
from sqlmodel import Session
from src.services.task_service import TaskService
from src.models.task import TaskCreate, TaskUpdate


def add_task(db_session: Session, user_id: str, title: str, description: Optional[str] = None) -> dict:
    """
    Add a new task for the user
    Args:
        db_session: Database session
        user_id: User identifier
        title: Task title
        description: Optional task description

    Returns:
        Dictionary with task details
    """
    task_create = TaskCreate(title=title, description=description, status="pending", priority="medium")
    task = TaskService.create_task(db_session, task_create, user_id)

    return {
        "success": True,
        "task_id": str(task.task_id),
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority
    }


def list_tasks(db_session: Session, user_id: str, status: Optional[str] = None) -> dict:
    """
    List tasks for the user with optional status filter
    Args:
        db_session: Database session
        user_id: User identifier
        status: Optional status filter ("pending", "completed", etc.)

    Returns:
        Dictionary with list of tasks
    """
    # Convert user_id to UUID for the service call
    from uuid import UUID
    user_uuid = UUID(user_id) if isinstance(user_id, str) else user_id

    tasks = TaskService.get_tasks_by_user_id(db_session, user_uuid, status=status)

    return {
        "success": True,
        "tasks": [
            {
                "task_id": str(task.task_id),
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "priority": task.priority
            }
            for task in tasks
        ]
    }


def complete_task(db_session: Session, user_id: str, task_id: str) -> dict:
    """
    Mark a task as completed
    Args:
        db_session: Database session
        user_id: User identifier
        task_id: Task identifier to complete

    Returns:
        Dictionary with operation result
    """
    from uuid import UUID
    user_uuid = UUID(user_id) if isinstance(user_id, str) else user_id
    task_uuid = UUID(task_id) if isinstance(task_id, str) else task_id

    task_update = TaskUpdate(status="completed")
    updated_task = TaskService.update_task(db_session, task_uuid, task_update, user_uuid)

    return {
        "success": True,
        "task_id": str(updated_task.task_id),
        "title": updated_task.title,
        "status": updated_task.status
    }


def update_task(db_session: Session, user_id: str, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> dict:
    """
    Update task details
    Args:
        db_session: Database session
        user_id: User identifier
        task_id: Task identifier to update
        title: New title (optional)
        description: New description (optional)

    Returns:
        Dictionary with operation result
    """
    from uuid import UUID
    user_uuid = UUID(user_id) if isinstance(user_id, str) else user_id
    task_uuid = UUID(task_id) if isinstance(task_id, str) else task_id

    # Create update object with provided fields only
    update_fields = {}
    if title is not None:
        update_fields["title"] = title
    if description is not None:
        update_fields["description"] = description

    task_update = TaskUpdate(**update_fields)
    updated_task = TaskService.update_task(db_session, task_uuid, task_update, user_uuid)

    return {
        "success": True,
        "task_id": str(updated_task.task_id),
        "title": updated_task.title,
        "description": updated_task.description,
        "status": updated_task.status
    }


def delete_task(db_session: Session, user_id: str, task_id: str) -> dict:
    """
    Delete a task
    Args:
        db_session: Database session
        user_id: User identifier
        task_id: Task identifier to delete

    Returns:
        Dictionary with operation result
    """
    from uuid import UUID
    user_uuid = UUID(user_id) if isinstance(user_id, str) else user_id
    task_uuid = UUID(task_id) if isinstance(task_id, str) else task_id

    success = TaskService.delete_task(db_session, task_uuid, user_uuid)

    return {
        "success": success,
        "task_id": task_id,
        "message": f"Task {task_id} deleted successfully" if success else f"Failed to delete task {task_id}"
    }