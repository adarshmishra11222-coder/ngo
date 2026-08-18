# Setup Guide for NSWF Wikipedia Readiness Platform

## System Requirements

- **Python**: 3.11 or higher
- **Node.js**: 18.0 or higher
- **npm**: 9.0 or higher
- **PostgreSQL**: 12 or higher
- **Git**: Latest version

## Quick Start (5 minutes)

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit .env with your PostgreSQL credentials
# DATABASE_URL=postgresql://username:password@localhost:5432/nswf_wikipedia_db
```

### 2. Database Setup

```bash
# Create PostgreSQL database
createdb nswf_wikipedia_db

# Or connect to PostgreSQL and run:
# CREATE DATABASE nswf_wikipedia_db;
# CREATE USER nswf_user WITH PASSWORD 'nswf_password';
# GRANT ALL PRIVILEGES ON DATABASE nswf_wikipedia_db TO nswf_user;

# Run migrations (when using Alembic in Phase 2)
# For now, tables are created automatically on app startup
```

### 3. Run Backend

```bash
# From backend directory with venv activated
python -m uvicorn app.main:app --reload

# Server will start at http://localhost:8000
# API documentation available at http://localhost:8000/docs
```

### 4. Frontend Setup

```bash
# Open new terminal, navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev

# Application will open at http://localhost:5173
```

### 5. Test the Application

1. **Register a new account**
   - Go to http://localhost:5173/register
   - Fill in details and create account

2. **Login**
   - Use credentials from registration
   - Should be redirected to dashboard

3. **View Demo Dashboard**
   - See metrics and charts
   - All data is demo data at this stage

## Environment Variables

### Backend (.env)

```env
# Database
DATABASE_URL=postgresql://nswf_user:nswf_password@localhost:5432/nswf_wikipedia_db

# Server
ENVIRONMENT=development
DEBUG=True

# Security
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS
CORS_ORIGINS=["http://localhost:5173","http://localhost:3000"]

# File Storage
UPLOAD_DIRECTORY=./uploads
MAX_FILE_SIZE=52428800

# AI (optional, for Phase 4+)
# OPENAI_API_KEY=your-api-key
# LLM_MODEL=gpt-4
```

## Project Structure

### Backend (`/backend`)

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app initialization
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── auth.py              # Authentication utilities
│   ├── models.py            # SQLAlchemy ORM models
│   ├── schemas.py           # Pydantic request/response schemas
│   ├── api/                 # API route handlers (Phase 2+)
│   ├── services/            # Business logic (Phase 2+)
│   └── utils/               # Helper functions
├── alembic/                 # Database migrations (Phase 2+)
├── tests/                   # Test suite
├── requirements.txt         # Python dependencies
├── .env.example             # Example environment file
└── .gitignore
```

### Frontend (`/frontend`)

```
frontend/
├── src/
│   ├── main.tsx            # App entry point
│   ├── App.tsx             # Root component
│   ├── index.css           # Global styles
│   ├── pages/              # Page components
│   │   ├── DashboardPage.tsx
│   │   ├── LoginPage.tsx
│   │   └── RegisterPage.tsx
│   ├── components/         # Reusable components
│   │   └── Layout.tsx
│   ├── services/           # API client
│   │   └── api.ts
│   ├── store/              # Zustand stores
│   │   └── authStore.ts
│   ├── types/              # TypeScript types
│   ├── hooks/              # Custom React hooks
│   └── utils/              # Utility functions
├── public/                 # Static assets
├── index.html              # HTML template
├── package.json            # Dependencies
├── vite.config.ts          # Vite configuration
├── tailwind.config.js      # Tailwind CSS configuration
├── postcss.config.js       # PostCSS configuration
├── tsconfig.json           # TypeScript configuration
└── .gitignore
```

## Available API Endpoints (Phase 1)

### Authentication

- `POST /api/v1/auth/register` - Create new account
- `POST /api/v1/auth/login` - Login and get tokens
- `POST /api/v1/auth/logout` - Logout
- `POST /api/v1/auth/refresh` - Refresh access token

### Health Checks

- `GET /health` - Basic health check
- `GET /api/v1/health` - API health check
- `GET /` - Root endpoint with info

### Interactive API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Troubleshooting

### Database Connection Error

**Problem**: `psycopg2.OperationalError: could not connect to server`

**Solution**:
1. Verify PostgreSQL is running: `psql --version`
2. Check DATABASE_URL in .env file
3. Ensure database exists: `psql -U postgres -l`
4. Create database if needed: `createdb nswf_wikipedia_db`

### Port Already in Use

**Backend (8000)**:
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :8000
kill -9 <PID>
```

**Frontend (5173)**:
```bash
# Windows
netstat -ano | findstr :5173
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :5173
kill -9 <PID>
```

### CORS Errors

If you see CORS errors in browser console:
1. Verify `CORS_ORIGINS` in backend `.env` includes frontend URL
2. Ensure backend is running on port 8000
3. Ensure frontend is running on port 5173
4. Check that the proxy in `vite.config.ts` is configured correctly

### Module Not Found

**Backend**: Ensure virtual environment is activated
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

**Frontend**: Reinstall dependencies
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

## Development Workflow

### Adding a New Feature

1. **Backend**
   - Add models in `app/models.py` if needed
   - Add schemas in `app/schemas.py`
   - Create API routes in `app/api/`
   - Add business logic in `app/services/`

2. **Frontend**
   - Create page component in `src/pages/`
   - Add Zustand store in `src/store/` if needed
   - Add routes to `src/App.tsx`
   - Style with Tailwind CSS

3. **Test**
   - Test API endpoints in Swagger UI
   - Test frontend in browser
   - Check console for errors

### Running Tests (Phase 2+)

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Building for Production

**Frontend**:
```bash
cd frontend
npm run build
# Output in dist/
```

**Backend**:
Set `DEBUG=False` in `.env` and use production ASGI server:
```bash
pip install gunicorn
gunicorn app.main:app -w 4
```

## Next Steps

- **Phase 2**: Implement Sources and Claims management
- **Phase 3**: Build Citation system
- **Phase 4**: Develop Article Builder with AI assistance
- **Phase 5**: Create Wikipedia Compliance Checker
- **Phase 6**: Add Media Library
- **Phase 7**: Implement Reports and Export
- **Phase 8**: Testing and UI Polish

## Support & Documentation

- **API Docs**: [docs/API.md](docs/API.md)
- **Database Schema**: [docs/DATABASE.md](docs/DATABASE.md)
- **Architecture**: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **README**: [README.md](README.md)

## Important Notes

✅ **Phase 1 Complete**:
- Project structure established
- Authentication system implemented
- Database models defined
- Frontend scaffolding complete
- Dashboard framework ready

🔄 **In Development**:
- All remaining phases as per timeline

⚠️ **Remember**:
- Never push `.env` files to version control
- Change `SECRET_KEY` in production
- Always use HTTPS in production
- Validate all user inputs
- Never auto-publish to Wikipedia

---

**Status**: Ready for Phase 2 Development
**Last Updated**: 2026-08-18
