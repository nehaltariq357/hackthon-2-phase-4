# Chatbot MCP Integration

This project implements a conversational task management system that integrates with MCP (Model Context Protocol) tools. The system provides a natural language interface allowing users to manage tasks through conversation while maintaining stateless architecture and JWT-based authentication.

## Project Overview

- **Backend**: FastAPI-based REST API with PostgreSQL database
- **Frontend**: React-based chat interface
- **Authentication**: JWT-based authentication
- **MCP Integration**: Model Context Protocol for AI tool integration
- **Architecture**: Stateless design with persistent conversation history

## Setup Instructions

### Prerequisites
- Python 3.11+
- Node.js 16+
- PostgreSQL database

### Backend Setup
1. Navigate to the backend directory: `cd backend`
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and configure your environment variables
4. Start the server: `uvicorn src.main:app --reload`

### Frontend Setup
1. Navigate to the frontend directory: `cd frontend`
2. Install dependencies: `npm install`
3. Copy `.env.example` to `.env` and configure your environment variables
4. Start the development server: `npm start`

### Environment Variables

#### Backend (.env)
```
DATABASE_URL=postgresql://username:password@localhost/dbname
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

#### Frontend (.env)
```
REACT_APP_API_URL=http://localhost:8000
REACT_APP_JWT_SECRET=your-jwt-secret
```