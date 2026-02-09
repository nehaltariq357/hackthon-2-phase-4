# Data Model: Chatbot MCP Integration

## Entities

### Conversation
Represents a collection of messages between a user and the chatbot

**Fields**:
- `conversation_id` (UUID, Primary Key): Unique identifier for the conversation
- `user_id` (String): Identifier of the user who owns this conversation
- `title` (String, Optional): Optional title for the conversation
- `created_at` (DateTime): Timestamp when the conversation started
- `updated_at` (DateTime): Timestamp when the conversation was last updated
- `status` (String): Current status of the conversation (active/archived)

**Relationships**:
- One-to-many with Message entity (one conversation contains many messages)
- Many-to-one with User entity (many conversations belong to one user)

### Message
Represents an individual message within a conversation

**Fields**:
- `message_id` (UUID, Primary Key): Unique identifier for the message
- `conversation_id` (UUID, Foreign Key): Reference to the conversation this message belongs to
- `sender_type` (String): Indicates the sender type ('user' or 'agent')
- `sender_id` (String): Identifier of the specific sender
- `content` (Text): The actual message content
- `timestamp` (DateTime): When the message was sent
- `message_type` (String): Type of message ('text', 'tool_call', 'tool_response', 'system')
- `tool_call_data` (JSON, Optional): Data for tool calls (name, parameters, result)

**Relationships**:
- Many-to-one with Conversation entity (many messages belong to one conversation)

### Task
Represents a user task managed by the system

**Fields**:
- `task_id` (UUID, Primary Key): Unique identifier for the task
- `user_id` (String): Identifier of the user who owns this task
- `title` (String): Task title
- `description` (Text, Optional): Task description
- `status` (String): Task status ('pending', 'completed')
- `due_date` (Date, Optional): Deadline for the task
- `priority` (String): Priority level ('low', 'medium', 'high')
- `created_at` (DateTime): When the task was created
- `completed_at` (DateTime, Optional): When the task was completed

**Relationships**:
- Many-to-one with User entity (many tasks belong to one user)
- Can be referenced in Message.tool_call_data when tasks are created/modified through conversations

### User
Represents a system user authenticated via JWT

**Fields**:
- `user_id` (String, Primary Key): Unique identifier for the user
- `email` (String, Unique): User's email address
- `username` (String): User's display name
- `created_at` (DateTime): When the user account was created
- `last_login` (DateTime): When the user last logged in

**Relationships**:
- One-to-many with Conversation entity (one user has many conversations)
- One-to-many with Task entity (one user has many tasks)

## Validation Rules

### Conversation
- `user_id` must exist in User table
- `status` must be either 'active' or 'archived'
- `title` length must be between 1 and 100 characters if provided

### Message
- `conversation_id` must exist in Conversation table
- `sender_type` must be either 'user' or 'agent'
- `message_type` must be one of 'text', 'tool_call', 'tool_response', 'system'
- `content` length must be between 1 and 4000 characters
- `timestamp` must not be in the future

### Task
- `user_id` must exist in User table
- `status` must be either 'pending' or 'completed'
- `priority` must be one of 'low', 'medium', 'high'
- `due_date` must not be before `created_at` if both are set
- `completed_at` must not be before `created_at` if both are set

### User
- `email` must be a valid email format
- `email` must be unique across all users
- `username` length must be between 3 and 50 characters

## State Transitions

### Task Status
- `pending` → `completed` when task is completed via `complete_task` operation
- `completed` → `pending` when task is reopened via `update_task` operation

### Conversation Status
- `active` → `archived` when conversation is archived by user
- `archived` → `active` when conversation is restored by user