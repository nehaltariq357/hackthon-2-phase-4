# Chat Database Schema

## Conversation Table

Stores information about individual conversation threads:

**Table Name**: `conversations`

**Columns**:
- `conversation_id` (Primary Key): UUID, unique identifier for the conversation
- `user_id`: String, identifier of the user who owns this conversation
- `title`: String, optional title for the conversation
- `created_at`: Timestamp, when the conversation started
- `updated_at`: Timestamp, when the conversation was last updated
- `status`: String, current status of the conversation (active/archived)

**Indexes**:
- Index on `user_id` for fast user-based lookups
- Index on `created_at` for chronological ordering

## Message Table

Stores individual messages within conversations:

**Table Name**: `messages`

**Columns**:
- `message_id` (Primary Key): UUID, unique identifier for the message
- `conversation_id` (Foreign Key): UUID, references the conversation this message belongs to
- `sender_type`: String, indicates the sender ('user' or 'agent')
- `sender_id`: String, identifier of the specific sender
- `content`: Text, the actual message content
- `timestamp`: Timestamp, when the message was sent
- `message_type`: String, type of message ('text', 'tool_call', 'tool_response', 'system')
- `tool_call_data`: JSON, optional data for tool calls (name, parameters, result)

**Indexes**:
- Index on `conversation_id` for fast conversation-based lookups
- Index on `timestamp` for chronological ordering
- Composite index on `conversation_id` and `timestamp` for efficient conversation history retrieval

## Relations with Users & Tasks

### User Relations
- `messages.sender_id` links to the user's identity from the authentication system
- `conversations.user_id` directly identifies which user owns the conversation
- Access control ensures users can only access their own conversations and messages

### Task Relations
- Task-related messages are identified by `message_type` and `tool_call_data`
- Tool call data contains references to specific task IDs operated on during the conversation
- The database stores the relationship between conversations and tasks through message content and tool call data