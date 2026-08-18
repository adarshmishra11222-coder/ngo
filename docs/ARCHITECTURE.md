# Architecture Overview - NSWF Wikipedia Readiness Platform

## System Design

The NSWF Wikipedia Readiness Platform is built as a modern web application with clear separation between frontend and backend, following microservices principles while keeping it monolithic for Phase 1.

```
┌─────────────────────────────────────────────────────────────┐
│                      CLIENT BROWSER                          │
└────────────────────────────┬────────────────────────────────┘
                             │ HTTP/HTTPS
                             ↓
┌─────────────────────────────────────────────────────────────┐
│                  REACT FRONTEND (Port 5173)                  │
├─────────────────────────────────────────────────────────────┤
│ ┌────────────────────────────────────────────────────────┐  │
│ │ Pages: Login, Register, Dashboard, Research, Claims... │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ Components: Layout, Cards, Charts, Forms, Tables       │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ State Management (Zustand): Auth, Research Data        │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ Services: API Client with Axios & Interceptors         │  │
│ └────────────────────────────────────────────────────────┘  │
└────────────────────────────┬────────────────────────────────┘
                             │ REST API Calls
                             ↓
┌─────────────────────────────────────────────────────────────┐
│                 FASTAPI BACKEND (Port 8000)                 │
├─────────────────────────────────────────────────────────────┤
│ ┌────────────────────────────────────────────────────────┐  │
│ │ API Routes: /auth, /sources, /claims, /articles...    │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ Middleware: CORS, Auth Token Validation               │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ Services: Business Logic Layer                        │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ Schemas: Request/Response Validation (Pydantic)       │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ Models: ORM Models (SQLAlchemy)                       │  │
│ └────────────────────────────────────────────────────────┘  │
└────────────────────────────┬────────────────────────────────┘
                             │ SQL Queries
                             ↓
┌─────────────────────────────────────────────────────────────┐
│            POSTGRESQL DATABASE (Port 5432)                  │
├─────────────────────────────────────────────────────────────┤
│ ┌────────────────────────────────────────────────────────┐  │
│ │ Tables: users, sources, claims, citations, articles... │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ Relationships: Foreign Keys, Indexes, Views           │  │
│ ├────────────────────────────────────────────────────────┤  │
│ │ Data: Research materials, claims, metadata            │  │
│ └────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Frontend Architecture

### Technology Stack
- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite for fast development
- **Styling**: Tailwind CSS for responsive design
- **State Management**: Zustand for lightweight state
- **HTTP Client**: Axios with interceptors
- **Charts**: Recharts for data visualization
- **Routing**: React Router v6
- **Icons**: Lucide React

### Directory Structure
```
frontend/src/
├── pages/              # Page components (Dashboard, Login, etc.)
├── components/         # Reusable UI components
├── store/              # Zustand stores (auth, data)
├── services/           # API client and utilities
├── types/              # TypeScript type definitions
├── hooks/              # Custom React hooks
├── utils/              # Helper functions
├── styles/             # Global CSS
└── main.tsx            # React entry point
```

### State Management Pattern

```
Component → useAuthStore (Zustand) → Persist to LocalStorage
            ↓
        API Call via apiClient
            ↓
        Response → Update Store
            ↓
        Component Re-renders
```

### API Client Architecture

The API client (`services/api.ts`) includes:
- Request interceptors for adding auth tokens
- Response interceptors for token refresh
- Automatic retry on 401 Unauthorized
- Centralized error handling
- All standard HTTP methods (GET, POST, PUT, DELETE, PATCH)

## Backend Architecture

### Technology Stack
- **Framework**: FastAPI (async Python)
- **ORM**: SQLAlchemy with async support (Phase 2+)
- **Database**: PostgreSQL
- **Authentication**: JWT tokens
- **Validation**: Pydantic models
- **Security**: bcrypt for password hashing
- **ASGI Server**: Uvicorn

### Directory Structure
```
backend/app/
├── main.py             # FastAPI app initialization
├── config.py           # Configuration management
├── database.py         # SQLAlchemy setup
├── auth.py             # JWT utilities
├── models.py           # ORM models
├── schemas.py          # Pydantic schemas
├── api/                # Route handlers (Phase 2+)
│   ├── auth.py
│   ├── sources.py
│   ├── claims.py
│   ├── articles.py
│   └── ...
├── services/           # Business logic (Phase 2+)
├── utils/              # Helpers
└── __init__.py
```

### Request Flow

```
1. Request arrives → CORS Middleware
2. → Route handler
3. → Authentication check
4. → Pydantic schema validation
5. → Database query via SQLAlchemy
6. → Business logic processing
7. → Response schema creation
8. → JSON serialization
9. → Response to client
```

### Authentication Flow

```
Client                          Backend
  │                               │
  ├─── POST /auth/register ──────→│
  │                               ├─ Validate email/username
  │                               ├─ Hash password
  │                               ├─ Create user
  │                               │
  │←─── 200 User Created ────────┤
  │                               │
  │
  ├─── POST /auth/login ─────────→│
  │    (email, password)          ├─ Verify password
  │                               ├─ Generate tokens
  │←─── access_token, refresh ────┤
  │     refresh_token             │
  │                               │
  │
  ├─── GET /dashboard ───────────→│
  │    (Authorization header)     ├─ Verify token
  │                               ├─ Check expiry
  │←─── Dashboard data ───────────┤
  │                               │
  │
  ├─── POST /auth/refresh ──────→│
  │    (refresh_token)            ├─ Verify refresh token
  │←─── new access_token ────────┤
```

## Data Flow Diagram

### Creating a Claim

```
User fills form
    ↓
Frontend validates
    ↓
POST /api/v1/claims
    ↓
Backend: Receive ClaimCreate schema
    ↓
Validate with Pydantic
    ↓
Create Claim model instance
    ↓
Save to database
    ↓
Return ClaimResponse with ID
    ↓
Frontend stores in Zustand
    ↓
Update UI
```

### Verifying a Claim

```
User selects claim
    ↓
User chooses verification status
    ↓
PUT /api/v1/claims/{id}
    ↓
Backend: Update verification_status
    ↓
Create VerificationLog entry
    ↓
Update confidence_score
    ↓
Save changes
    ↓
Return updated claim
    ↓
Frontend updates display
    ↓
Dashboard metrics refresh
```

## Security Architecture

### Authentication
- JWT tokens with secure signing
- Access tokens (short-lived: 30 min)
- Refresh tokens (long-lived: 7 days)
- Secure password hashing with bcrypt

### Authorization
- Role-based access control (RBAC)
- Route protection via JWT verification
- Database-level constraints

### Data Protection
- CORS headers configured
- HTTPS enforced in production
- SQL injection prevention via ORM
- Input validation with Pydantic
- Secure cookie configuration (Phase 2+)

### Secrets Management
- Environment variables for sensitive data
- Never commit .env files
- Different secrets per environment
- Key rotation strategy (Phase 2+)

## Database Architecture

### Normalization
- Third normal form (3NF) applied
- Proper foreign key relationships
- No data redundancy
- Referential integrity enforced

### Indexing Strategy
```
Primary Keys (automatic):
- users.id
- sources.id
- claims.id
- etc.

Foreign Keys (automatic):
- users.id (referenced by sources, claims, etc.)

Custom Indexes:
- sources(source_tier) - for filtering
- claims(verification_status) - for filtering
- users(email, username) - for authentication
- (And many more as per DATABASE.md)
```

### Query Optimization
- Eager loading for relationships (Phase 2+)
- Query result pagination
- Database views for complex reports (Phase 2+)
- Full-text search support (Phase 2+)

## API Design Principles

### RESTful Design
- Standard HTTP methods (GET, POST, PUT, DELETE)
- Resource-based URLs (/sources, /claims, /articles)
- Proper status codes (200, 201, 400, 401, 404, 500)
- JSON request/response format

### Versioning
- API version in URL: `/api/v1/`
- Backward compatibility maintained
- Clear migration path to v2

### Documentation
- Swagger UI at /docs
- ReDoc at /redoc
- API.md documentation

## Scalability Considerations

### Phase 1 (Current)
- Monolithic architecture
- SQLite optional for development
- PostgreSQL for production
- Single server deployment

### Phase 2+ (Future)
- API layer separation
- Microservices where appropriate
- Database connection pooling
- Caching layer (Redis)
- Message queue (Celery) for async tasks
- CDN for static assets
- Load balancing

### Performance Optimization
- Database indexes on filter columns
- Pagination for large datasets
- Lazy loading of components
- Frontend code splitting
- Backend query optimization
- API response caching (Phase 3+)

## Deployment Architecture

### Development
```
Developer Machine
├── Frontend (Vite dev server: 5173)
├── Backend (Uvicorn: 8000)
└── PostgreSQL (local or Docker)
```

### Production (Recommended)
```
Internet
  ↓
nginx (reverse proxy + SSL)
  ├─ /        → Frontend (React SPA build)
  ├─ /api     → Backend (Gunicorn + Uvicorn)
  └─ /static  → Static assets (CDN)
  ↓
Separate Database Server
  └─ PostgreSQL with replication
```

## Testing Architecture (Phase 8)

### Unit Tests
- Backend: pytest for Python code
- Frontend: Vitest/Jest for components

### Integration Tests
- API endpoint testing
- Database transaction testing
- End-to-end workflows

### E2E Tests
- Playwright for user workflows
- Cross-browser testing

## CI/CD Pipeline (Phase 8)

```
Push to Repository
  ↓
GitHub Actions (or similar)
  ├─ Run tests
  ├─ Run linting
  ├─ Build backend
  ├─ Build frontend
  ├─ Run security checks
  ↓
Deploy to Staging
  ├─ Run integration tests
  ├─ Manual review
  ↓
Deploy to Production
  ├─ Database migrations
  ├─ Hot reload
  ├─ Health checks
```

## Error Handling Strategy

### Frontend
- API error responses
- User-friendly error messages
- Error boundary components
- Toast notifications
- Fallback UI

### Backend
- Pydantic validation errors → 400 Bad Request
- Authentication errors → 401 Unauthorized
- Permission errors → 403 Forbidden
- Not found → 404 Not Found
- Server errors → 500 Internal Server Error
- Structured error responses

## Logging & Monitoring (Phase 8)

### Backend Logging
- Request/response logs
- Database query logs
- Error tracking
- Performance metrics

### Frontend Logging
- User interactions
- API call tracking
- Error reporting

### Monitoring
- Application health checks
- Database performance
- API response times
- Error rates
- User activity

## Backup & Disaster Recovery

### Database Backups
- Full backups: Daily
- Incremental: Every 6 hours
- Point-in-time recovery: 7 days
- Offsite storage: Required

### Code Backups
- Git repository
- Multiple remote origins
- Branch protection

### Disaster Recovery Plan
- RTO (Recovery Time Objective): 2 hours
- RPO (Recovery Point Objective): 1 hour
- Regular backup testing
- Documented recovery procedures

---

## Phase Progression

### Phase 1 ✅ (COMPLETE)
- Architecture established
- Database schema designed
- Authentication implemented
- Frontend scaffolding complete
- API foundation ready

### Phase 2 (Next)
- Sources CRUD API
- Claims management
- Dashboard population
- Research workspace UI

### Phase 3
- Citation generation
- Claim verification system
- Source quality assessment

### Phase 4
- Article builder
- AI-assisted drafting
- Wikipedia template support

### Phase 5
- Compliance checker
- Neutrality detection
- Verifiability scoring

### Phase 6
- Media library
- Copyright tracking
- Image metadata

### Phase 7
- Export system
- Report generation
- Bibliography tools

### Phase 8
- Testing suite
- Security hardening
- Performance optimization
- UI polish

---

**Last Updated**: 2026-08-18
**Status**: Phase 1 Architecture Complete
