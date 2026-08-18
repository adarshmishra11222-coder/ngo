# NSWF Wikipedia Readiness & Digital Documentation Platform

A comprehensive research and documentation platform designed to research, verify, document, and prepare reliable information about the Nisarg Srishti Welfare Foundation (NSWF) for potential Wikipedia publication.

## 🎯 Core Objectives

- **Research Management**: Centralized research workspace for collecting and organizing sources
- **Source Verification**: Categorize and evaluate sources (Tier A, B, C) for reliability
- **Claim Management**: Extract, verify, and track claims from sources
- **Citation System**: Auto-generate properly formatted citations
- **Article Builder**: Create neutral, encyclopedic Wikipedia-style drafts
- **Wikipedia Compliance**: Automated checker for neutrality, verifiability, and structure
- **Media Library**: Organize photos with copyright and licensing metadata
- **Reports & Export**: Generate comprehensive documentation packages

## 🛡️ Key Principles

✅ **Neutral Point of View** - No promotional language
✅ **Verifiability-First** - Every claim must be sourced
✅ **Source Independence** - Clear separation of primary vs secondary sources
✅ **Ethical Safeguards** - No fabrication, manipulation, or auto-publication
✅ **Transparent Research** - Complete audit trail of all information

## 🏗️ Technology Stack

- **Frontend**: React 18 + TypeScript + Tailwind CSS + Vite
- **Backend**: FastAPI + Python 3.11+ + SQLAlchemy
- **Database**: PostgreSQL with proper normalization
- **Authentication**: JWT-based secure session management
- **Charts**: Recharts for data visualization
- **Editor**: TipTap for rich text editing
- **File Storage**: Local filesystem (cloud-ready architecture)

## 📁 Project Structure

```
nswf-wikipedia-platform/
├── backend/                      # FastAPI application
│   ├── app/
│   │   ├── main.py              # FastAPI app initialization
│   │   ├── database.py          # Database connection & session
│   │   ├── auth/                # Authentication logic
│   │   ├── models/              # SQLAlchemy models
│   │   ├── schemas/             # Pydantic request/response schemas
│   │   ├── api/                 # API route handlers
│   │   ├── services/            # Business logic
│   │   └── utils/               # Helper functions
│   ├── alembic/                 # Database migrations
│   ├── tests/                   # Test suite
│   ├── requirements.txt         # Python dependencies
│   ├── .env.example             # Environment variables template
│   └── pytest.ini               # Test configuration
├── frontend/                     # React + TypeScript application
│   ├── src/
│   │   ├── main.tsx             # App entry point
│   │   ├── App.tsx              # Root component
│   │   ├── pages/               # Page components
│   │   ├── components/          # Reusable components
│   │   ├── hooks/               # Custom React hooks
│   │   ├── services/            # API client
│   │   ├── store/               # State management (Zustand)
│   │   ├── types/               # TypeScript type definitions
│   │   ├── styles/              # Global styles
│   │   └── utils/               # Utility functions
│   ├── public/                  # Static assets
│   ├── index.html               # HTML template
│   ├── package.json             # Dependencies
│   ├── tsconfig.json            # TypeScript config
│   ├── vite.config.ts           # Vite config
│   └── tailwind.config.js       # Tailwind CSS config
├── database/
│   ├── schema.sql               # Database schema
│   ├── migrations/              # Migration scripts
│   └── demo_data.sql            # Demo data for testing
├── docs/
│   ├── API.md                   # API documentation
│   ├── DATABASE.md              # Database schema documentation
│   ├── ARCHITECTURE.md          # Architecture overview
│   └── DEVELOPMENT.md           # Development guide
├── docker-compose.yml           # Docker services (optional)
├── .gitignore                   # Git ignore rules
└── SETUP.md                     # Setup instructions
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 12+

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
cp .env.example .env
# Update .env with your database credentials
alembic upgrade head
python -m uvicorn app.main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:5173` to access the application.

## 📊 Core Features (Phases)

### Phase 1: Architecture & Authentication ✅
- Project structure
- PostgreSQL schema
- JWT authentication
- User roles and permissions

### Phase 2: Dashboard & Research Management
- Admin dashboard with metrics
- Research workspace
- Source management library
- Basic CRUD operations

### Phase 3: Claim Verification & Citations
- Claim extraction and management
- Verification status tracking
- Citation generation (Wikipedia format)
- Source linking

### Phase 4: Article Builder & AI-Assisted Drafting
- Wikipedia structure templates
- Rich text editor
- AI-assisted content generation
- Draft versioning

### Phase 5: Wikipedia Compliance Checker
- Neutrality detection
- Verifiability scoring
- Promotional language detection
- Source quality analysis

### Phase 6: Media Library & Copyright
- Image upload and management
- Copyright/licensing metadata
- Media quality checker
- Wikimedia Commons compatibility check

### Phase 7: Reports & Export
- Readiness assessment report
- Export (PDF, DOCX, Markdown, Wikitext)
- Research database CSV export
- Bibliography generation

### Phase 8: Testing & Polish
- Comprehensive test suite
- Security hardening
- UI/UX refinement
- Performance optimization

## 📝 Database Schema Highlights

- **users**: User accounts and authentication
- **organizations**: NSWF organization profile
- **sources**: Research sources with reliability tier
- **claims**: Factual statements extracted from research
- **claim_sources**: Many-to-many relationship (claims → sources)
- **article_sections**: Wikipedia article structure
- **article_versions**: Version control for drafted articles
- **citations**: Formatted citations in multiple formats
- **media_assets**: Photographs and documents with copyright metadata
- **events**: Timeline events
- **programs**: NSWF programs and initiatives
- **verification_logs**: Audit trail for all verification actions

## 🔐 Security Features

- JWT authentication with refresh tokens
- Role-based access control (Admin, Researcher, Editor, Reviewer, Viewer)
- Password hashing with bcrypt
- SQL injection prevention via SQLAlchemy ORM
- CORS configuration
- Input validation with Pydantic
- Audit logging for sensitive operations

## 📋 Wikipedia Compliance Built-In

The platform enforces Wikipedia standards:
- ✅ Neutral Point of View (NPOV) checking
- ✅ Verifiability (WP:V) enforcement
- ✅ Reliable Sourcing (WP:RS) assessment
- ✅ No Original Research (WP:OR) detection
- ✅ Conflict of Interest (WP:COI) warnings
- ✅ Copyright compliance checks

## 🧪 Demo Data

The application includes realistic demo data for NSWF:
- Sample sources across all tiers
- Example claims with various verification statuses
- Demo citations and article sections
- All demo data clearly marked as "DEMO/REQUIRES VERIFICATION"

## 📚 API Overview

### Authentication
- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - Login
- `POST /api/auth/logout` - Logout
- `POST /api/auth/refresh` - Refresh token

### Sources
- `GET /api/sources` - List all sources
- `POST /api/sources` - Create source
- `GET /api/sources/{id}` - Get source details
- `PUT /api/sources/{id}` - Update source
- `DELETE /api/sources/{id}` - Delete source

### Claims
- `GET /api/claims` - List all claims
- `POST /api/claims` - Create claim
- `PUT /api/claims/{id}` - Update claim & verification status
- `DELETE /api/claims/{id}` - Delete claim

### Article Building
- `GET /api/articles` - List article versions
- `POST /api/articles/generate-draft` - Generate Wikipedia draft
- `POST /api/articles/check-compliance` - Run compliance check
- `POST /api/articles/export` - Export article

### Media
- `POST /api/media/upload` - Upload image
- `GET /api/media` - List media assets
- `PUT /api/media/{id}` - Update copyright metadata

### Reports
- `GET /api/reports/readiness` - Readiness assessment
- `GET /api/reports/summary` - Research summary

## 📖 Documentation

- [API Documentation](docs/API.md)
- [Database Schema](docs/DATABASE.md)
- [Architecture Guide](docs/ARCHITECTURE.md)
- [Development Guide](docs/DEVELOPMENT.md)

## ⚖️ Ethical Safeguards

This platform explicitly prevents:
- ❌ Inventing sources or citations
- ❌ Generating fake URLs
- ❌ Fabricating statistics or awards
- ❌ Auto-publishing to Wikipedia
- ❌ Removing unfavorable information
- ❌ Presenting organization claims as independent reporting

All external data requires human verification before inclusion in final draft.

## 📄 License

This project is designed for educational and research purposes. Always adhere to Wikipedia's policies when using generated content.

## 🤝 Contributing

This is a specialized research platform. For contributions, please maintain the principle of neutrality and verifiability at all times.

---

**Status**: Phase 1 Development - Architecture & Authentication
**Last Updated**: 2026-08-18
