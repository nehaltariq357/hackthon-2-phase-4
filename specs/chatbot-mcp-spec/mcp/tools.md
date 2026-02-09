# MCP Tools Specification

## Task Management Tools

### add_task

**Description**: Creates a new task for the authenticated user

**Input Schema**:
```json
{
  "title": "String representing the task title",
  "description": "Optional string with task details",
  "due_date": "Optional ISO 8601 date string",
  "priority": "Optional string ('low', 'medium', 'high')"
}
```

**Output Schema**:
```json
{
  "task_id": "Unique identifier for the created task",
  "title": "The task title as stored",
  "description": "The task description as stored",
  "status": "Task status ('pending')",
  "created_at": "ISO 8601 timestamp of creation"
}
```

**Example Usage**:
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "priority": "medium"
}
```

### list_tasks

**Description**: Retrieves all tasks for the authenticated user

**Input Schema**:
```json
{
  "filter": "Optional string ('all', 'pending', 'completed')",
  "sort_by": "Optional string ('created_at', 'due_date', 'priority')",
  "limit": "Optional integer for maximum results"
}
```

**Output Schema**:
```json
{
  "tasks": [
    {
      "task_id": "Unique identifier",
      "title": "Task title",
      "description": "Task description",
      "status": "Task status ('pending', 'completed')",
      "due_date": "ISO 8601 date string or null",
      "priority": "Priority level",
      "created_at": "ISO 8601 timestamp",
      "completed_at": "ISO 8601 timestamp or null"
    }
  ],
  "total_count": "Total number of tasks matching filter"
}
```

**Example Usage**:
```json
{
  "filter": "pending",
  "sort_by": "due_date"
}
```

### update_task

**Description**: Updates an existing task for the authenticated user

**Input Schema**:
```json
{
  "task_id": "Required string - identifier of task to update",
  "title": "Optional string - new title",
  "description": "Optional string - new description",
  "due_date": "Optional ISO 8601 date string - new due date",
  "priority": "Optional string ('low', 'medium', 'high') - new priority",
  "status": "Optional string ('pending', 'completed') - new status"
}
```

**Output Schema**:
```json
{
  "task_id": "Identifier of updated task",
  "title": "Updated task title",
  "description": "Updated task description",
  "status": "Updated task status",
  "due_date": "Updated due date or null",
  "priority": "Updated priority",
  "updated_at": "ISO 8601 timestamp of update"
}
```

**Example Usage**:
```json
{
  "task_id": "abc123def456",
  "status": "completed"
}
```

### complete_task

**Description**: Marks an existing task as completed

**Input Schema**:
```json
{
  "task_id": "Required string - identifier of task to complete"
}
```

**Output Schema**:
```json
{
  "task_id": "Identifier of completed task",
  "status": "New status ('completed')",
  "completed_at": "ISO 8601 timestamp of completion"
}
```

**Example Usage**:
```json
{
  "task_id": "xyz789uvw012"
}
```

### delete_task

**Description**: Removes a task from the user's task list

**Input Schema**:
```json
{
  "task_id": "Required string - identifier of task to delete"
}
```

**Output Schema**:
```json
{
  "task_id": "Identifier of deleted task",
  "deleted": "Boolean indicating successful deletion",
  "deleted_at": "ISO 8601 timestamp of deletion"
}
```

**Example Usage**:
```json
{
  "task_id": "ghi345jkl678"
}
```