# Development Guide - NSWF Wikipedia Readiness Platform

## Getting Started for Developers

This guide will help you understand how to develop features, fix bugs, and contribute to the NSWF Wikipedia Readiness Platform.

## Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 12+
- Git
- VS Code or similar editor with TypeScript/Python support

## Initial Setup

### 1. Clone and Install

```bash
# Clone the repository
git clone <repository-url>
cd ngo

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env

# Frontend setup
cd ../frontend
npm install
```

### 2. Database Setup

```bash
# Create PostgreSQL database
psql -U postgres
CREATE DATABASE nswf_wikipedia_db;
CREATE USER nswf_user WITH PASSWORD 'nswf_password';
GRANT ALL PRIVILEGES ON DATABASE nswf_wikipedia_db TO nswf_user;
```

### 3. Start Development Servers

```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate
python -m uvicorn app.main:app --reload

# Terminal 2 - Frontend
cd frontend
npm run dev
```

## Code Structure

### Backend Structure

```
backend/app/
├── main.py              # FastAPI initialization (PHASE 1 ✓)
├── config.py            # Configuration (PHASE 1 ✓)
├── database.py          # Database connection (PHASE 1 ✓)
├── auth.py              # JWT utilities (PHASE 1 ✓)
├── models.py            # SQLAlchemy ORM (PHASE 1 ✓)
├── schemas.py           # Pydantic validation (PHASE 1 ✓)
├── api/                 # Route handlers
│   ├── __init__.py
│   ├── auth.py          # Auth endpoints (PHASE 1 ✓)
│   ├── sources.py       # Sources endpoints (PHASE 2)
│   ├── claims.py        # Claims endpoints (PHASE 3)
│   ├── articles.py      # Article endpoints (PHASE 4)
│   ├── citations.py     # Citations endpoints (PHASE 3)
│   ├── media.py         # Media endpoints (PHASE 6)
│   ├── compliance.py    # Compliance endpoints (PHASE 5)
│   └── dashboard.py     # Dashboard endpoints (PHASE 2)
├── services/            # Business logic
│   ├── __init__.py
│   ├── source_service.py
│   ├── claim_service.py
│   ├── article_service.py
│   ├── compliance_service.py
│   └── ...
└── utils/               # Helper functions
    ├── __init__.py
    ├── validators.py
    ├── enums.py
    └── ...
```

### Frontend Structure

```
frontend/src/
├── pages/               # Full page components
│   ├── LoginPage.tsx        (PHASE 1 ✓)
│   ├── RegisterPage.tsx      (PHASE 1 ✓)
│   ├── DashboardPage.tsx     (PHASE 2)
│   ├── ResearchPage.tsx      (PHASE 2)
│   ├── SourcesPage.tsx       (PHASE 2)
│   ├── ClaimsPage.tsx        (PHASE 3)
│   ├── ArticleBuilderPage.tsx (PHASE 4)
│   ├── CompliancePage.tsx    (PHASE 5)
│   ├── MediaLibraryPage.tsx  (PHASE 6)
│   ├── ReportsPage.tsx       (PHASE 7)
│   └── NotFoundPage.tsx      (PHASE 1 ✓)
├── components/          # Reusable components
│   ├── Layout.tsx           (PHASE 1 ✓)
│   ├── Card.tsx
│   ├── Modal.tsx
│   ├── Form.tsx
│   ├── Table.tsx
│   ├── Chart.tsx
│   └── ...
├── store/               # Zustand stores
│   ├── authStore.ts         (PHASE 1 ✓)
│   ├── researchStore.ts     (PHASE 2)
│   ├── claimsStore.ts       (PHASE 3)
│   └── ...
├── services/            # API communication
│   ├── api.ts               (PHASE 1 ✓)
│   ├── sourceService.ts     (PHASE 2)
│   ├── claimService.ts      (PHASE 3)
│   └── ...
├── types/               # TypeScript interfaces
│   ├── index.ts
│   ├── models.ts
│   └── api.ts
├── hooks/               # Custom React hooks
│   ├── useAuth.ts
│   ├── useFetch.ts
│   └── ...
├── utils/               # Helper functions
│   ├── format.ts
│   ├── validate.ts
│   └── ...
└── main.tsx             # Entry point (PHASE 1 ✓)
```

## Adding a New Feature

### Example: Implementing Phase 2 - Sources Management

#### Step 1: Backend - Create API Route

**File**: `backend/app/api/sources.py`

```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Source, User
from app.schemas import SourceCreate, SourceResponse
from app.auth import verify_token

router = APIRouter(prefix="/sources", tags=["sources"])

@router.post("", response_model=SourceResponse)
def create_source(
    source_data: SourceCreate,
    db: Session = Depends(get_db),
    token: str = Depends(verify_token)
):
    """Create a new source."""
    # Get user from token
    user_id = int(token.get("sub"))
    
    # Create source
    new_source = Source(
        **source_data.dict(),
        created_by_id=user_id
    )
    db.add(new_source)
    db.commit()
    db.refresh(new_source)
    return new_source

@router.get("", response_model=list[SourceResponse])
def list_sources(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
    token: str = Depends(verify_token)
):
    """List all sources."""
    sources = db.query(Source).offset(skip).limit(limit).all()
    return sources
```

#### Step 2: Update Main App to Include Route

**File**: `backend/app/main.py`

```python
from app.api import sources

# Include routers
app.include_router(sources.router, prefix="/api/v1")
```

#### Step 3: Frontend - Create API Service

**File**: `frontend/src/services/sourceService.ts`

```typescript
import { apiClient } from './api'

export interface Source {
  id: number
  title: string
  url: string
  source_type: string
  source_tier: string
  created_at: string
  // ... other fields
}

export const sourceService = {
  async createSource(data: any) {
    const response = await apiClient.post<Source>('/sources', data)
    return response.data
  },

  async listSources(skip = 0, limit = 50) {
    const response = await apiClient.get<Source[]>('/sources', {
      params: { skip, limit }
    })
    return response.data
  },

  async getSource(id: number) {
    const response = await apiClient.get<Source>(`/sources/${id}`)
    return response.data
  },

  async updateSource(id: number, data: any) {
    const response = await apiClient.put<Source>(`/sources/${id}`, data)
    return response.data
  },

  async deleteSource(id: number) {
    await apiClient.delete(`/sources/${id}`)
  }
}
```

#### Step 4: Frontend - Create Zustand Store

**File**: `frontend/src/store/researchStore.ts`

```typescript
import { create } from 'zustand'
import { Source } from '../services/sourceService'

interface ResearchState {
  sources: Source[]
  loading: boolean
  error: string | null
  setSources: (sources: Source[]) => void
  addSource: (source: Source) => void
  setLoading: (loading: boolean) => void
  setError: (error: string | null) => void
}

export const useResearchStore = create<ResearchState>((set) => ({
  sources: [],
  loading: false,
  error: null,

  setSources: (sources) => set({ sources }),
  addSource: (source) => set((state) => ({
    sources: [...state.sources, source]
  })),
  setLoading: (loading) => set({ loading }),
  setError: (error) => set({ error }),
}))
```

#### Step 5: Frontend - Create Page Component

**File**: `frontend/src/pages/SourcesPage.tsx`

```typescript
import React, { useEffect, useState } from 'react'
import { sourceService } from '../services/sourceService'
import { useResearchStore } from '../store/researchStore'

function SourcesPage() {
  const { sources, loading, setSources } = useResearchStore()
  const [showForm, setShowForm] = useState(false)

  useEffect(() => {
    loadSources()
  }, [])

  const loadSources = async () => {
    try {
      const data = await sourceService.listSources()
      setSources(data)
    } catch (error) {
      console.error('Failed to load sources', error)
    }
  }

  const handleCreateSource = async (formData: any) => {
    try {
      const newSource = await sourceService.createSource(formData)
      setSources([...sources, newSource])
      setShowForm(false)
    } catch (error) {
      console.error('Failed to create source', error)
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Sources</h1>
        <button 
          onClick={() => setShowForm(!showForm)}
          className="btn-primary"
        >
          Add Source
        </button>
      </div>

      {/* Source list or form */}
      {loading ? (
        <p>Loading...</p>
      ) : (
        <div className="space-y-4">
          {sources.map((source) => (
            <div key={source.id} className="card">
              <h3 className="font-semibold">{source.title}</h3>
              <p className="text-slate-600 text-sm">{source.url}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default SourcesPage
```

#### Step 6: Add Route to App

**File**: `frontend/src/App.tsx`

```typescript
import SourcesPage from './pages/SourcesPage'

// In Routes:
<Route
  path="/sources"
  element={
    <ProtectedRoute>
      <Layout>
        <SourcesPage />
      </Layout>
    </ProtectedRoute>
  }
/>
```

## Common Development Tasks

### Adding a New Model

1. Add model to `backend/app/models.py`
2. Create schema in `backend/app/schemas.py`
3. Create API routes in appropriate file in `backend/app/api/`
4. Add service logic in `backend/app/services/`
5. Create frontend service in `frontend/src/services/`
6. Create Zustand store in `frontend/src/store/`
7. Create page/component in `frontend/src/pages/` or `components/`

### Handling Errors

**Backend**:
```python
if not source:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Source not found"
    )
```

**Frontend**:
```typescript
try {
  const data = await sourceService.getSource(id)
} catch (error: any) {
  const message = error.response?.data?.detail || 'Failed to load'
  setError(message)
}
```

### Using the API Client

**Frontend**:
```typescript
import { apiClient } from './services/api'

// GET
const response = await apiClient.get('/sources', { params: { skip: 0 } })

// POST
const response = await apiClient.post('/sources', { title: '...' })

// PUT
const response = await apiClient.put('/sources/1', { title: 'Updated' })

// DELETE
await apiClient.delete('/sources/1')
```

### Database Migrations

When the schema changes (Phase 2+):

```bash
cd backend

# Create migration
alembic revision --autogenerate -m "Add new column to sources"

# Review generated migration in alembic/versions/

# Apply migration
alembic upgrade head
```

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Code Style

**Python** (Backend):
```bash
pip install black flake8

# Format
black app/

# Lint
flake8 app/
```

**TypeScript** (Frontend):
```bash
npm run lint

# Auto-fix
npm run lint -- --fix
```

## Debugging

### Backend Debugging

```python
# Add debug print
print(f"DEBUG: {variable}")

# Use debugger
import pdb; pdb.set_trace()
```

### Frontend Debugging

```typescript
// Console log
console.log('DEBUG:', variable)

// Debugger
debugger;
```

### API Debugging

1. Check Swagger UI: http://localhost:8000/docs
2. Use browser DevTools Network tab
3. Check terminal logs for request/response details

## Phase Development Checklist

For each new phase, follow this checklist:

- [ ] Create models in `models.py`
- [ ] Create schemas in `schemas.py`
- [ ] Create API routes in `api/`
- [ ] Create services in `services/`
- [ ] Create frontend pages/components
- [ ] Create Zustand stores
- [ ] Create API services
- [ ] Add routes to `App.tsx`
- [ ] Add navigation links
- [ ] Test all CRUD operations
- [ ] Test error handling
- [ ] Add unit tests
- [ ] Add integration tests
- [ ] Update documentation
- [ ] Create demo data

## Performance Tips

### Backend
- Use `lazy=False` for frequently accessed relationships
- Paginate large result sets
- Use database indexes on filter columns
- Cache computed values

### Frontend
- Use `React.memo()` for expensive components
- Implement virtual scrolling for large lists
- Lazy load images
- Code split routes

## Security Best Practices

### Backend
- Always validate user input with Pydantic
- Use prepared statements (automatic with SQLAlchemy ORM)
- Check user permissions before operations
- Never log sensitive data
- Use HTTPS in production

### Frontend
- Never store sensitive data in localStorage
- Always use HTTPS when calling API
- Escape user input in templates
- Validate on client and server

## Deployment Preparation

Before deploying to production:

1. Change `SECRET_KEY` in `.env`
2. Set `DEBUG=False`
3. Use production database
4. Set up HTTPS
5. Configure proper CORS origins
6. Run full test suite
7. Review database backups
8. Plan rollback strategy

## Common Issues

### CORS Error
- Verify `CORS_ORIGINS` in backend `.env`
- Restart backend after changing `.env`
- Check frontend proxy in `vite.config.ts`

### Database Connection Failed
- Ensure PostgreSQL is running
- Check `DATABASE_URL` in `.env`
- Verify user permissions

### Token Invalid
- Tokens expire after 30 minutes
- Use refresh token to get new access token
- Check browser console for errors

## Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **React Docs**: https://react.dev/
- **SQLAlchemy Docs**: https://docs.sqlalchemy.org/
- **PostgreSQL Docs**: https://www.postgresql.org/docs/
- **Pydantic Docs**: https://docs.pydantic.dev/
- **Tailwind CSS**: https://tailwindcss.com/
- **Zustand**: https://github.com/pmndrs/zustand

## Getting Help

1. Check existing issues on GitHub
2. Review API documentation
3. Check console for error messages
4. Review backend logs
5. Ask in team chat

---

**Happy Coding!**

---

**Last Updated**: 2026-08-18
**Status**: Phase 1 Complete - Ready for Phase 2 Development
