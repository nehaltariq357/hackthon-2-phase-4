<!--
Sync Impact Report:
- Version change: 1.1.0 → 1.2.0
- Modified principles: None renamed
- Added sections:
  * VII. Container-First Deployment (MANDATORY)
  * VIII. Kubernetes-Native Architecture (MANDATORY)
  * IX. AI-Assisted DevOps (MANDATORY)
  * X. Scalability & Health Monitoring (MANDATORY)
  * XI. Secrets Management (MANDATORY)
- Removed sections: None
- Templates requiring updates:
  * ✅ .specify/templates/plan-template.md (needs K8s/Docker context)
  * ✅ .specify/templates/spec-template.md (needs deployment requirements)
  * ✅ .specify/templates/tasks-template.md (needs deployment tasks phase)
- Follow-up TODOs: None
-->
# Hackathon-2 Phase-4 Constitution (K8s + AI DevOps)

## Core Principles

### I. Spec-Driven Development (MANDATORY)
All development must follow spec-driven development using Spec-Kit Plus methodology. No implementation work begins without a structured spec. All code must reference specs for validation and compliance. This applies to both human and AI developers.
<!-- Rationale: Ensures requirements are clearly understood before implementation, reducing rework and defects -->

### II. MCP-Only Architecture (MANDATORY)
All system interactions must occur through MCP (Model Context Protocol) tools and services. Direct database access, filesystem operations, or system-level manipulations by agents are strictly prohibited. All operations must flow through approved MCP interfaces.
<!-- Rationale: Maintains system security, ensures auditability, prevents unauthorized access to sensitive resources -->

### III. Stateless Server Design (MANDATORY)
All server components must be designed as stateless services. No persistent session data, no local storage dependencies, and support for horizontal scaling without shared state. All state must be managed externally in designated persistence layers.
<!-- Rationale: Enables horizontal scaling, supports cloud-native deployments, ensures system resilience -->

### IV. AI-Agent Constraint Enforcement (MANDATORY)
AI agents must operate within defined boundaries: no manual coding outside MCP tools, no shortcuts bypassing established workflows, and strict adherence to automated processes. Human oversight is required for all architectural decisions.
<!-- Rationale: Ensures consistent development practices, prevents rogue implementations, maintains code quality standards -->

### V. Production-Quality Code Standards
Write production-ready code from the start. Implement proper error handling, logging, monitoring readiness, and performance considerations. No "temporary" or "prototype" code in main branches. All code must pass automated quality checks.
<!-- Rationale: Reduces technical debt, ensures system reliability, reduces operational burden -->

### VI. Cloud-Native System Design
Prepare all systems for cloud deployment. Implement stateless services where possible, support horizontal scaling, implement health checks, and follow 12-factor app principles. Infrastructure must be defined as code.
<!-- Rationale: Enables scalability, supports modern deployment practices, ensures system reliability -->

### VII. Container-First Deployment (MANDATORY)
All applications must be containerized using Docker. Every service must have a Dockerfile with multi-stage builds for optimization. Container images must be built with security best practices (non-root users, minimal base images, vulnerability scanning). AI agents like Gordon must be leveraged for intelligent container configuration.
<!-- Rationale: Ensures consistent deployment environments, enables portability, supports Kubernetes orchestration -->

### VIII. Kubernetes-Native Architecture (MANDATORY)
All deployments must target Kubernetes (local Minikube for development). Infrastructure must be defined using Helm charts with proper templating for environment-specific configurations. Services must expose health check endpoints (/health, /ready) for Kubernetes probes. Resource limits and requests must be defined for all containers.
<!-- Rationale: Standardizes orchestration, enables declarative infrastructure, supports production-grade deployments -->

### IX. AI-Assisted DevOps (MANDATORY)
DevOps workflows must leverage AI agents for intelligent automation. Use Docker AI Agent (Gordon) for container optimization, kubectl-ai for Kubernetes operations, and Kagent for orchestration intelligence. All AI-assisted operations must be auditable and reversible. Human approval required for production deployments.
<!-- Rationale: Accelerates DevOps workflows, reduces human error, maintains intelligent automation with oversight -->

### X. Scalability & Health Monitoring (MANDATORY)
All services must implement horizontal scaling capabilities. Frontend services must support multiple replicas (minimum 2 for high availability). Backend services must support auto-scaling based on resource utilization. Health monitoring endpoints must be implemented for liveness and readiness probes. Metrics must be exposed for observability platforms.
<!-- Rationale: Ensures high availability, supports dynamic load handling, enables proactive issue detection -->

### XI. Secrets Management (MANDATORY)
Secrets must never be committed to version control. All repositories must include .env.example with dummy values for documentation. Real secrets must be stored in .env files (git-ignored) for local development. Kubernetes deployments must use Secrets or ConfigMaps for sensitive data. Secret rotation procedures must be documented.
<!-- Rationale: Prevents credential leaks, supports secure configuration management, enables compliance -->

## Development Workflow
Development follows incremental implementation with verification at each phase. Use feature flags for incomplete functionality, maintain backward compatibility where required, and implement proper rollback mechanisms. All changes must be traceable through the spec-driven process.

### Implementation Requirements
- Incremental development with verification at each phase
- Code reviews required for all changes
- Automated testing coverage for all functionality
- Documentation updates with each feature addition
- Performance benchmarks maintained
- MCP tool usage for all operations
- No manual coding by AI agents
- Dockerfile and Helm chart creation for all services
- Health check endpoints for all deployments
- Resource limits defined for all containers

## Deployment Architecture

### Local Development (Minikube)
All developers must run Minikube for local Kubernetes testing. Services must be deployable locally using Helm charts. Port-forwarding or Ingress must be configured for local access. Local deployments must mirror production architecture.

### Container Standards
- Multi-stage Docker builds for size optimization
- Non-root user execution in containers
- Minimal base images (Alpine, Distroless)
- Layer caching optimization
- Security scanning before deployment
- Version tagging with semantic versioning

### Kubernetes Standards
- Helm charts for all services with values.yaml templating
- Namespace isolation for environments
- Resource quotas and limits defined
- Horizontal Pod Autoscaler (HPA) for backend services
- Replica count minimum 2 for frontend services
- ConfigMaps for non-sensitive configuration
- Secrets for sensitive data
- Service mesh readiness (optional but recommended)

### AI Agent Integration
- Gordon for Dockerfile generation and optimization
- kubectl-ai for intelligent Kubernetes operations
- Kagent for orchestration and deployment intelligence
- All AI operations logged and auditable
- Human approval gates for critical operations

## Security and Data Handling
All user data must be properly isolated, encrypted in transit and at rest, and accessed only through authenticated channels. Follow security best practices including input validation, output encoding, and proper session management. MCP tools must enforce all security constraints.

### Data Isolation Requirements
- Per-user data access controls
- Tenant isolation for multi-user systems
- Audit logging for data access
- GDPR/privacy compliance
- Secure data deletion procedures
- MCP-controlled access only

### Container Security
- No secrets in container images
- Regular vulnerability scanning
- Minimal attack surface (minimal base images)
- Non-root user execution
- Read-only root filesystems where possible
- Network policies for pod-to-pod communication

## Governance
This constitution supersedes all other development practices and guidelines. All team members and AI agents must comply with these principles. Any deviation requires documented justification and approval through MCP-controlled processes.

### Amendment Process
- Changes to this constitution require team consensus and AI agent compliance verification
- Major changes need architectural review and MCP tool assessment
- Updates must be propagated to all dependent artifacts through automated processes
- Both humans and AI agents must acknowledge receipt of changes

### Compliance Monitoring
- Regular compliance reviews during code reviews
- Automated MCP-based checks in CI/CD pipeline
- Container security scanning in CI/CD
- Kubernetes manifest validation in CI/CD
- Training for new team members and AI agent reconfiguration
- Periodic constitution reviews and updates
- MCP access logging and monitoring

**Version**: 1.2.0 | **Ratified**: 2026-02-05 | **Last Amended**: 2026-02-08
