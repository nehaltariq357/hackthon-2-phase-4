# Phase III: AI-Powered Todo Chatbot - Deployment Guide

## Overview

This guide covers the deployment of the AI-powered todo chatbot with MCP architecture and OpenAI integration.

## Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL database (Neon DB recommended)
- OpenAI API key

## Backend Setup

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the `backend/` directory:

```env
DATABASE_URL=postgresql://username:password@host/database
SECRET_KEY=your-super-secret-jwt-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
OPENAI_API_KEY=sk-your-openai-api-key-here
```

**Important:**
- Replace `DATABASE_URL` with your actual PostgreSQL connection string
- Generate a secure `SECRET_KEY` (use `openssl rand -hex 32`)
- Add your OpenAI API key

### 3. Initialize Database

The database tables will be created automatically on first run. To manually initialize:

```bash
python -c "from src.database import create_db_and_tables; create_db_and_tables()"
```

### 4. Run Backend Server

```bash
cd backend
python main.py
```

Or with uvicorn:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`

## Frontend Setup

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure Environment Variables

Create a `.env` file in the `frontend/` directory:

```env
REACT_APP_API_URL=http://localhost:8000
```

For production, update this to your deployed backend URL.

### 3. Run Frontend

```bash
npm start
```

The frontend will be available at `http://localhost:3000`

## Testing the Chatbot

### 1. Register a User

```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "testpassword123"}'
```

### 2. Login

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "testpassword123"}'
```

Save the `access_token` from the response.

### 3. Test Chat Endpoint

```bash
curl -X POST http://localhost:8000/api/{user_id}/chat \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "Add a task to buy groceries"}'
```

### 4. Test Natural Language Commands

Try these commands in the chat interface:
- "Add a task to buy groceries"
- "Show me all my tasks"
- "List my pending tasks"
- "Mark task [ID] as complete"
- "Update task [ID] to buy milk instead"
- "Delete task [ID]"

## Architecture

### Backend Components

- **FastAPI**: Web framework for API endpoints
- **SQLModel**: ORM for database operations
- **OpenAI**: Natural language understanding with function calling
- **JWT**: Authentication and authorization
- **PostgreSQL**: Data persistence

### MCP Tools

All task operations are implemented as stateless MCP-style tools:
- `add_task`: Create new tasks
- `list_tasks`: List tasks with optional filtering
- `complete_task`: Mark tasks as completed
- `update_task`: Update task details
- `delete_task`: Remove tasks

### Frontend Components

- **ChatInterface**: Main chat UI component
- **React**: UI framework
- **Axios**: HTTP client for API calls

## Security

- All chat endpoints require JWT authentication
- User data isolation enforced at database level
- CORS configured (restrict origins in production)
- Environment variables for sensitive data
- Password hashing with bcrypt

## Production Deployment

### Backend (Recommended: Railway, Render, or Fly.io)

1. Set environment variables in your hosting platform
2. Ensure PostgreSQL database is accessible
3. Deploy with `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Frontend (Recommended: Vercel or Netlify)

1. Set `REACT_APP_API_URL` to your backend URL
2. Build: `npm run build`
3. Deploy the `build/` directory

### Environment Variables Checklist

**Backend:**
- ✅ DATABASE_URL
- ✅ SECRET_KEY
- ✅ OPENAI_API_KEY
- ✅ ALGORITHM (HS256)
- ✅ ACCESS_TOKEN_EXPIRE_MINUTES

**Frontend:**
- ✅ REACT_APP_API_URL

## Monitoring and Logs

- Backend logs are output to stdout
- Monitor OpenAI API usage in OpenAI dashboard
- Database queries can be logged by setting `echo=True` in engine creation

## Troubleshooting

### "Invalid or expired token"
- Check JWT token is being sent in Authorization header
- Verify SECRET_KEY matches between token creation and validation
- Check token hasn't expired (default 30 minutes)

### "OpenAI API error"
- Verify OPENAI_API_KEY is set correctly
- Check OpenAI API quota and billing
- Review OpenAI API status page

### "Database connection failed"
- Verify DATABASE_URL is correct
- Check database is accessible from your deployment
- Ensure database user has proper permissions

### "CORS error"
- Update CORS origins in `main.py` to include your frontend URL
- In production, replace `allow_origins=["*"]` with specific origins

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token
- `POST /auth/logout` - Logout (client-side token removal)

### Chat
- `POST /api/{user_id}/chat` - Send message to chatbot

### Tasks (Direct API)
- `GET /tasks/{user_id}` - List tasks
- `POST /tasks/{user_id}` - Create task
- `PUT /tasks/{user_id}/{task_id}` - Update task
- `DELETE /tasks/{user_id}/{task_id}` - Delete task

### Health
- `GET /health` - Health check endpoint

## Performance

- Target: Sub-3 second response times
- OpenAI API typically responds in 1-2 seconds
- Database queries optimized with proper indexing
- Stateless architecture enables horizontal scaling

## Next Steps

1. Add conversation history UI
2. Implement task search and filtering in chat
3. Add support for task priorities and due dates via chat
4. Implement conversation archiving
5. Add analytics and usage tracking
