# Database Schema - NSWF Wikipedia Readiness Platform

## Overview

The database uses PostgreSQL with a fully normalized relational schema. All tables are created automatically on application startup via SQLAlchemy ORM.

## Enums and Constants

### User Role
- `admin` - Full system access
- `researcher` - Can research and verify
- `editor` - Can edit article drafts
- `reviewer` - Can review content
- `viewer` - Read-only access

### Source Type
- `newspaper` - News publication
- `magazine` - Magazine article
- `academic_paper` - Peer-reviewed paper
- `government_document` - Government publication
- `ngo_report` - NGO/Non-profit report
- `book` - Published book
- `website` - Web article
- `social_media` - Social media post
- `press_release` - Official press release
- `interview` - Interview or statement
- `video` - Video content
- `other` - Other source type

### Source Tier (Reliability)
- `tier_a` - Strong sources (reputable newspapers, academic, government)
- `tier_b` - Moderate sources (local news, established online platforms)
- `tier_c` - Weak/Primary sources (NSWF official, self-published)

### Source Independence
- `independent` - Secondary source reporting independently
- `primary` - Organization-created material

### Verification Status
- `verified` - Claim verified against reliable sources
- `partially_verified` - Some aspects verified, others pending
- `unverified` - No verification attempted or sources not found
- `conflicting_sources` - Different sources contradict each other
- `needs_review` - Awaiting reviewer assessment

### Media Readiness Status
- `ready` - Media is ready for use
- `needs_metadata` - Missing metadata (alt text, source info, etc.)
- `needs_copyright_verification` - Copyright status unclear
- `not_suitable` - Not suitable for Wikipedia (quality, rights, etc.)

### License Type
- `public_domain` - No copyright restrictions
- `creative_commons` - Creative Commons license
- `permission_obtained` - Permission received from copyright holder
- `organization_owned` - Organization owns copyright
- `unknown` - License status unknown
- `copyright_restricted` - Copyrighted, use restricted

---

## Table Schemas

### users

Stores user account information and authentication data.

```sql
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  username VARCHAR(100) UNIQUE NOT NULL,
  full_name VARCHAR(255) NOT NULL,
  hashed_password VARCHAR(255) NOT NULL,
  role ENUM('admin', 'researcher', 'editor', 'reviewer', 'viewer') NOT NULL,
  is_active BOOLEAN DEFAULT TRUE,
  is_verified BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_username ON users(username);
```

**Relationships**:
- `1:N` → sources (created_by_user)
- `1:N` → claims (created_by_user)
- `1:N` → articles (created_by_user)
- `1:N` → verification_logs (verified_by_user)
- `1:N` → reviews (reviewer)
- `1:N` → research_notes (created_by_user)

---

### organizations

Stores organizational profile information (NSWF).

```sql
CREATE TABLE organizations (
  id SERIAL PRIMARY KEY,
  official_name VARCHAR(255) UNIQUE NOT NULL,
  abbreviation VARCHAR(50) UNIQUE,
  description TEXT,
  organization_type VARCHAR(100),
  founded_date TIMESTAMP WITH TIME ZONE,
  founder VARCHAR(255),
  headquarters VARCHAR(255),
  website VARCHAR(500),
  mission TEXT,
  vision TEXT,
  areas_of_work JSON,
  organization_overview_source VARCHAR(500),
  organization_overview_verification_status ENUM(...),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_organizations_name ON organizations(official_name);
CREATE INDEX idx_organizations_abbr ON organizations(abbreviation);
```

**Relationships**:
- `1:N` → programs
- `1:N` → collaborations
- `1:N` → events
- `1:N` → media_assets

---

### sources

Stores research sources (articles, papers, reports, etc.).

```sql
CREATE TABLE sources (
  id SERIAL PRIMARY KEY,
  title VARCHAR(500) NOT NULL,
  url VARCHAR(1000) UNIQUE,
  author VARCHAR(255),
  publisher VARCHAR(255),
  publication_date TIMESTAMP WITH TIME ZONE,
  access_date TIMESTAMP WITH TIME ZONE,
  source_type ENUM(...) NOT NULL,
  source_tier ENUM('tier_a', 'tier_b', 'tier_c') NOT NULL,
  independence ENUM('independent', 'primary') NOT NULL,
  reliability_score FLOAT DEFAULT 0.0,
  description TEXT,
  full_text TEXT,
  notes TEXT,
  created_by_id INTEGER NOT NULL REFERENCES users(id),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_sources_title ON sources(title);
CREATE INDEX idx_sources_url ON sources(url);
CREATE INDEX idx_sources_tier ON sources(source_tier);
CREATE INDEX idx_sources_independence ON sources(independence);
CREATE INDEX idx_sources_created_by ON sources(created_by_id);
```

**Relationships**:
- `N:N` → claims (via claim_sources junction table)
- `1:N` → research_notes

---

### claims

Stores factual claims extracted from sources.

```sql
CREATE TABLE claims (
  id SERIAL PRIMARY KEY,
  claim_text TEXT NOT NULL,
  category VARCHAR(100),
  verification_status ENUM(...) NOT NULL,
  confidence_score FLOAT DEFAULT 0.0,
  description TEXT,
  evidence_excerpt TEXT,
  researcher_notes TEXT,
  created_by_id INTEGER NOT NULL REFERENCES users(id),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_claims_verification_status ON claims(verification_status);
CREATE INDEX idx_claims_category ON claims(category);
CREATE INDEX idx_claims_created_by ON claims(created_by_id);
```

**Relationships**:
- `N:N` → sources (via claim_sources junction table)
- `1:N` → citations
- `1:N` → verification_logs

---

### claim_sources

Junction table for many-to-many relationship between claims and sources.

```sql
CREATE TABLE claim_sources (
  claim_id INTEGER PRIMARY KEY REFERENCES claims(id) ON DELETE CASCADE,
  source_id INTEGER PRIMARY KEY REFERENCES sources(id) ON DELETE CASCADE
);

CREATE INDEX idx_claim_sources_claim ON claim_sources(claim_id);
CREATE INDEX idx_claim_sources_source ON claim_sources(source_id);
```

---

### citations

Stores formatted citations for claims (supports multiple formats).

```sql
CREATE TABLE citations (
  id SERIAL PRIMARY KEY,
  claim_id INTEGER NOT NULL REFERENCES claims(id) ON DELETE CASCADE,
  citation_format VARCHAR(50) NOT NULL DEFAULT 'wikipedia',
  citation_text TEXT NOT NULL,
  last_name VARCHAR(255),
  first_name VARCHAR(255),
  title VARCHAR(500),
  work VARCHAR(500),
  publisher VARCHAR(255),
  publication_date TIMESTAMP WITH TIME ZONE,
  access_date TIMESTAMP WITH TIME ZONE,
  url VARCHAR(1000),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_citations_claim ON citations(claim_id);
CREATE INDEX idx_citations_format ON citations(citation_format);
```

---

### articles

Stores Wikipedia article versions.

```sql
CREATE TABLE articles (
  id SERIAL PRIMARY KEY,
  title VARCHAR(500) NOT NULL DEFAULT 'Nisarg Srishti Welfare Foundation',
  version_number INTEGER NOT NULL DEFAULT 1,
  version_name VARCHAR(100),
  content TEXT NOT NULL,
  status VARCHAR(50) NOT NULL DEFAULT 'draft',
  verified_claims_count INTEGER DEFAULT 0,
  total_claims_count INTEGER DEFAULT 0,
  citation_coverage FLOAT DEFAULT 0.0,
  neutrality_score FLOAT DEFAULT 0.0,
  verifiability_score FLOAT DEFAULT 0.0,
  compliance_score FLOAT DEFAULT 0.0,
  wikitext_format TEXT,
  created_by_id INTEGER NOT NULL REFERENCES users(id),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_articles_version ON articles(version_number);
CREATE INDEX idx_articles_status ON articles(status);
CREATE INDEX idx_articles_created_by ON articles(created_by_id);
```

**Relationships**:
- `1:N` → article_sections
- `1:N` → reviews

---

### article_sections

Stores individual sections within articles (Introduction, Background, etc.).

```sql
CREATE TABLE article_sections (
  id SERIAL PRIMARY KEY,
  article_id INTEGER NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
  section_name VARCHAR(255) NOT NULL,
  content TEXT,
  order INTEGER NOT NULL,
  has_unsupported_claims BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_article_sections_article ON article_sections(article_id);
```

---

### media_assets

Stores photographs, documents, and other media with copyright metadata.

```sql
CREATE TABLE media_assets (
  id SERIAL PRIMARY KEY,
  title VARCHAR(255) NOT NULL,
  description TEXT,
  file_path VARCHAR(500) UNIQUE NOT NULL,
  file_type VARCHAR(50) NOT NULL,
  file_size INTEGER NOT NULL,
  mime_type VARCHAR(100) NOT NULL,
  resolution VARCHAR(50),
  capture_date TIMESTAMP WITH TIME ZONE,
  location VARCHAR(255),
  photographer VARCHAR(255),
  copyright_owner VARCHAR(255),
  license_type ENUM(...) NOT NULL,
  permission_status VARCHAR(100),
  readiness_status ENUM(...) NOT NULL,
  related_article_section VARCHAR(255),
  organization_id INTEGER REFERENCES organizations(id),
  is_duplicate BOOLEAN DEFAULT FALSE,
  quality_issues JSON,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_media_assets_file_type ON media_assets(file_type);
CREATE INDEX idx_media_assets_readiness ON media_assets(readiness_status);
CREATE INDEX idx_media_assets_license ON media_assets(license_type);
CREATE INDEX idx_media_assets_organization ON media_assets(organization_id);
```

---

### events

Stores timeline events and campaigns.

```sql
CREATE TABLE events (
  id SERIAL PRIMARY KEY,
  organization_id INTEGER NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
  title VARCHAR(255) NOT NULL,
  description TEXT,
  event_date TIMESTAMP WITH TIME ZONE NOT NULL,
  location VARCHAR(255),
  event_type VARCHAR(100),
  is_verified BOOLEAN DEFAULT FALSE,
  source_reference VARCHAR(500),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_events_organization ON events(organization_id);
CREATE INDEX idx_events_date ON events(event_date);
```

---

### programs

Stores NSWF programs and initiatives.

```sql
CREATE TABLE programs (
  id SERIAL PRIMARY KEY,
  organization_id INTEGER NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
  name VARCHAR(255) NOT NULL,
  description TEXT,
  category VARCHAR(100),
  launch_date TIMESTAMP WITH TIME ZONE,
  is_active BOOLEAN DEFAULT TRUE,
  impact_metrics JSON,
  is_verified BOOLEAN DEFAULT FALSE,
  source_reference VARCHAR(500),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_programs_organization ON programs(organization_id);
CREATE INDEX idx_programs_category ON programs(category);
```

---

### collaborations

Stores partnerships and collaborations.

```sql
CREATE TABLE collaborations (
  id SERIAL PRIMARY KEY,
  organization_id INTEGER NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
  partner_name VARCHAR(255) NOT NULL,
  description TEXT,
  collaboration_type VARCHAR(100),
  start_date TIMESTAMP WITH TIME ZONE,
  end_date TIMESTAMP WITH TIME ZONE,
  is_current BOOLEAN DEFAULT TRUE,
  is_independently_verified BOOLEAN DEFAULT FALSE,
  source_reference VARCHAR(500),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_collaborations_organization ON collaborations(organization_id);
```

---

### verification_logs

Audit trail for all verification actions.

```sql
CREATE TABLE verification_logs (
  id SERIAL PRIMARY KEY,
  claim_id INTEGER NOT NULL REFERENCES claims(id) ON DELETE CASCADE,
  verified_by_id INTEGER NOT NULL REFERENCES users(id),
  verification_status ENUM(...) NOT NULL,
  notes TEXT,
  evidence_summary TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_verification_logs_claim ON verification_logs(claim_id);
CREATE INDEX idx_verification_logs_verified_by ON verification_logs(verified_by_id);
```

---

### reviews

Stores article reviews and feedback.

```sql
CREATE TABLE reviews (
  id SERIAL PRIMARY KEY,
  article_id INTEGER NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
  reviewer_id INTEGER NOT NULL REFERENCES users(id),
  status VARCHAR(50) NOT NULL,
  comments TEXT,
  issues_found JSON,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_reviews_article ON reviews(article_id);
CREATE INDEX idx_reviews_reviewer ON reviews(reviewer_id);
CREATE INDEX idx_reviews_status ON reviews(status);
```

---

### research_notes

Stores researcher notes and comments.

```sql
CREATE TABLE research_notes (
  id SERIAL PRIMARY KEY,
  source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
  created_by_id INTEGER NOT NULL REFERENCES users(id),
  note_text TEXT NOT NULL,
  is_important BOOLEAN DEFAULT FALSE,
  tags JSON,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_research_notes_source ON research_notes(source_id);
CREATE INDEX idx_research_notes_created_by ON research_notes(created_by_id);
```

---

## Data Flow

### Research Workflow

```
Sources (research materials)
    ↓
Claims (extracted facts)
    ↓
Verification Logs (audit trail)
    ↓
Citations (formatted references)
    ↓
Article Sections (grouped content)
    ↓
Articles (final draft)
    ↓
Reviews (human feedback)
```

### Key Relationships Summary

```
Organization (1) ─── (N) Programs
             ├─── (N) Collaborations
             ├─── (N) Events
             └─── (N) Media Assets

User (1) ─── (N) Created Sources
        ├─── (N) Created Claims
        ├─── (N) Created Articles
        ├─── (N) Verification Logs
        └─── (N) Reviews

Source (1) ─── (N) Claims (many-to-many)
        └─── (N) Research Notes

Claim (1) ─── (N) Citations
       ├─── (N) Verification Logs
       └─── (N) Sources (many-to-many)

Article (1) ─── (N) Article Sections
         └─── (N) Reviews
```

---

## Performance Considerations

### Indexes

Indexes are created on:
- Foreign keys (for JOIN performance)
- Frequently filtered columns (tier, status, verification_status)
- Frequently searched columns (title, email, username)
- Timestamp columns (for sorting)

### Query Optimization

For large datasets:
- Use pagination (skip/limit)
- Filter by verification status before joining
- Cache dashboard metrics
- Use database views for complex reports

### Data Archival

Consider archival strategy for:
- Old article versions (after 1 year)
- Obsolete research notes
- Deleted sources (soft deletes recommended)

---

## Backup Strategy

PostgreSQL backup recommendations:
- **Full backup**: Daily
- **Incremental backup**: Every 6 hours
- **Point-in-time recovery**: Enabled
- **Offsite storage**: Required

---

## Migration Path

When migrating from demo to production:
1. Verify data integrity
2. Run compliance checks
3. Validate all citations
4. Test export formats
5. Create production backup
6. Review Wikipedia policies
7. Schedule submission

---

**Last Updated**: 2026-08-18
**Status**: Phase 1 Complete - Full Schema Defined
