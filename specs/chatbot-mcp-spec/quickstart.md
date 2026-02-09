# Quickstart Guide: Chatbot MCP Integration

## Prerequisites

- Python 3.11+
- Node.js 18+ (for frontend development)
- PostgreSQL 12+ (or Docker for containerized setup)
- MCP server instance accessible

## Setup Instructions

### 1. Environment Configuration

First, copy the example environment files and configure your settings:

```bash
# Backend
cp backend/.env.example backend/.env
# Edit backend/.env with your configuration
```

Required environment variables:
```bash
# Database
DATABASE_URL=postgresql://username:password@localhost:5432/chatbot_db

# JWT Configuration
JWT_SECRET_KEY=your-super-secret-jwt-key-here
JWT_EXPIRATION_HOURS=24

# MCP Server
MCP_SERVER_URL=http://localhost:8080
MCP_TIMEOUT_SECONDS=30

# Application
PORT=8000
LOG_LEVEL=INFO
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8081
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Set up virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run database migrations
python -m src.core.database migrate

# Start the backend server
python -m src.main
```

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install JavaScript dependencies
npm install

# Start the development server
npm run dev
```

### 4. MCP Integration Setup

The system requires a running MCP server. You can:

1. Use an existing MCP server
2. Set up a local MCP development server
3. Use a mock MCP service for development

Configure the `MCP_SERVER_URL` in your environment variables to point to your MCP server.

## Running the Application

### Development Mode
```bash
# Terminal 1: Start backend
cd backend && python -m src.main

# Terminal 2: Start frontend
cd frontend && npm run dev
```

### Production Mode
```bash
# Build frontend assets
cd frontend && npm run build

# Start backend with production settings
cd backend && gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## API Endpoints

Once running, the main chat endpoint will be available at:
- POST http://localhost:8000/api/{user_id}/chat

Authentication is required via JWT token in the Authorization header:
```
Authorization: Bearer YOUR_JWT_TOKEN_HERE
```

## Testing the Setup

1. Start both backend and frontend servers
2. Access the frontend at http://localhost:3000
3. Authenticate using the system's authentication flow
4. Send a test message to the chat interface
5. Verify that:
   - Messages appear in the UI
   - JWT authentication is working
   - MCP tools are being called appropriately
   - Database operations complete successfully

## Troubleshooting

### Common Issues

**Database Connection Errors**:
- Verify DATABASE_URL is correctly set
- Ensure PostgreSQL server is running
- Check credentials are correct

**JWT Authentication Failures**:
- Confirm JWT_SECRET_KEY matches between services
- Check that tokens are properly formatted
- Verify token hasn't expired

**MCP Connection Issues**:
- Ensure MCP_SERVER_URL is accessible
- Verify network connectivity to MCP server
- Check MCP server logs for errors

### Logging

Backend logs are output to stdout. For more verbose logging, set LOG_LEVEL to DEBUG in your environment variables.

For additional help, consult the detailed documentation in the individual component README files.