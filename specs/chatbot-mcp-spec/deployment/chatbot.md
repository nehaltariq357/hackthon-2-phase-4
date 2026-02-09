# Chatbot Deployment Specification

## MCP Server Deployment

### Server Configuration
- **Container Platform**: Docker containerized deployment recommended
- **Orchestration**: Kubernetes for production environments, Docker Compose for development
- **Resource Allocation**: Minimum 1GB RAM, 1 CPU core (scale horizontally as needed)
- **Environment Variables**: Secure management through Kubernetes secrets or environment files

### Service Discovery
- **DNS**: Register service with internal DNS for easy discovery
- **Health Checks**: Implement readiness and liveness probes for orchestration
- **Load Balancing**: Configure for horizontal scaling with load balancer
- **Auto-scaling**: Set up based on CPU/memory metrics or request volume

### MCP Integration
- **Endpoint Configuration**: Properly configured MCP connection endpoints
- **Connection Pooling**: Optimized connection pooling for MCP communication
- **Retry Logic**: Configured retry mechanisms for transient failures
- **Timeout Settings**: Appropriate timeout values for different tool calls

## ChatKit Domain Allowlist

### CORS Configuration
- **Allowed Origins**: Whitelist domains where ChatKit is deployed
- **Allowed Methods**: GET, POST, OPTIONS for chat functionality
- **Allowed Headers**: Authorization, Content-Type, X-Requested-With
- **Credentials**: Secure handling of JWT tokens across domains

### Domain Restrictions
- **Frontend Domains**: Only allow traffic from approved frontend domains
- **Wildcard Usage**: Avoid wildcard (*) origins in production
- **Subdomain Support**: Allow specific subdomains as needed for staging/production
- **IP Restrictions**: Additional IP-based restrictions if required

### Security Headers
- **Content Security Policy**: Restrict content sources for XSS protection
- **Strict Transport Security**: Enforce HTTPS for all connections
- **Frame Options**: Prevent clickjacking attacks
- **Referrer Policy**: Control referrer information leakage

## Environment Variables

### Required Variables
```
DATABASE_URL: Database connection string with credentials
JWT_SECRET_KEY: Secret key for JWT token signing/validation
MCP_SERVER_URL: Base URL for MCP server connection
ALLOWED_ORIGINS: Comma-separated list of allowed frontend domains
LOG_LEVEL: Logging level (DEBUG, INFO, WARNING, ERROR)
```

### Optional Variables
```
PORT: Server port (default: 8000)
DATABASE_POOL_SIZE: Connection pool size (default: 20)
JWT_EXPIRATION_HOURS: JWT token expiration time (default: 24)
MCP_TIMEOUT_SECONDS: Timeout for MCP requests (default: 30)
MAX_MESSAGE_LENGTH: Maximum allowed message length (default: 4000)
CONVERSATION_RETENTION_DAYS: Days to retain conversation history (default: 30)
```

### Security Considerations
- **Secret Management**: Use Kubernetes secrets or secure vault for sensitive values
- **Variable Validation**: Validate all environment variables on startup
- **Default Values**: Sensible defaults for optional variables
- **Configuration Testing**: Verify configurations in staging before production