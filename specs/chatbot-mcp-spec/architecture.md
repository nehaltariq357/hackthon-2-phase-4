# Chatbot System Architecture

## System Components

The chatbot system consists of interconnected components following a layered architecture:

```
┌─────────────┐    ┌──────────────┐    ┌──────────────┐    ┌─────────────┐
│   ChatKit   │ -> │   FastAPI    │ -> │   Agent      │ -> │     MCP     │
│   (UI)      │    │   (Backend)  │    │   (AI)       │    │   (Tools)   │
└─────────────┘    └──────────────┘    └──────────────┘    └─────────────┘
                                                                  │
                                                            ┌─────────────┐
                                                            │   Database  │
                                                            │   (Tasks,   │
                                                            │  Messages)  │
                                                            └─────────────┘
```

### Component Descriptions

- **ChatKit**: Frontend UI component that provides the conversational interface
- **FastAPI**: Backend server handling HTTP requests, authentication, and routing
- **Agent**: AI component responsible for natural language understanding and response generation
- **MCP**: Model Context Protocol layer managing tool execution and external system integration
- **Database**: Persistent storage for conversations, messages, and task data

## JWT Authentication Flow

Authentication is enforced at the API gateway level:

1. **User Login**: User authenticates via existing authentication system
2. **Token Generation**: System generates JWT token with user claims
3. **Token Transmission**: Token sent to client and stored securely
4. **Request Authorization**: Each chat request includes JWT in Authorization header
5. **Token Validation**: FastAPI validates JWT signature and expiration
6. **User Context**: Valid token establishes user identity and permissions
7. **Data Access**: User context determines accessible conversations and tasks

## Stateless Request Lifecycle

Each request follows a stateless processing pattern:

1. **Request Arrival**: HTTP request arrives at FastAPI endpoint with JWT
2. **Authentication**: JWT is validated against issuer and expiration
3. **Authorization**: User permissions are verified for requested operation
4. **Input Processing**: Natural language input is extracted and prepared
5. **AI Processing**: Agent processes input and determines appropriate actions
6. **Tool Mapping**: Intent is mapped to specific MCP tools (add_task, list_tasks, etc.)
7. **Tool Execution**: MCP executes appropriate tool calls
8. **Response Generation**: AI formats tool results into natural language response
9. **Data Persistence**: Conversation and message data stored in database
10. **Response Delivery**: Formatted response sent back to client

No session state is maintained on the server between requests, ensuring horizontal scalability and fault tolerance.