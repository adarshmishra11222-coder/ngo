# API Documentation - NSWF Wikipedia Readiness Platform

## Overview

The NSWF Wikipedia Readiness Platform API is built with FastAPI and provides RESTful endpoints for research management, source verification, claim management, and article generation.

**Base URL**: `http://localhost:8000/api/v1`

**API Documentation**: 
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Authentication

The API uses JWT (JSON Web Tokens) for authentication.

### Getting an Access Token

**Endpoint**: `POST /auth/login`

**Request**:
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response** (200 OK):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_id": 1,
  "username": "john_doe",
  "role": "researcher"
}
```

### Using the Token

Add the token to all subsequent requests in the Authorization header:

```
Authorization: Bearer <access_token>
```

### Refreshing Token

**Endpoint**: `POST /auth/refresh`

**Request**:
```json
{
  "refresh_token": "<refresh_token>"
}
```

**Response** (200 OK):
```json
{
  "access_token": "<new_access_token>",
  "refresh_token": "<same_refresh_token>",
  "token_type": "bearer",
  "user_id": 1,
  "username": "john_doe",
  "role": "researcher"
}
```

## User Management

### Register New User

**Endpoint**: `POST /auth/register`

**Request**:
```json
{
  "email": "newuser@example.com",
  "username": "newuser",
  "full_name": "New User",
  "password": "securepassword123"
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "email": "newuser@example.com",
  "username": "newuser",
  "full_name": "New User",
  "role": "researcher",
  "is_active": true,
  "is_verified": false,
  "created_at": "2026-08-18T10:30:00Z"
}
```

### Logout

**Endpoint**: `POST /auth/logout`

**Response** (200 OK):
```json
{
  "message": "Successfully logged out"
}
```

## Sources API (Phase 2+)

### Create Source

**Endpoint**: `POST /sources`

**Headers**:
```
Authorization: Bearer <token>
```

**Request**:
```json
{
  "title": "NSWF Noise Pollution Campaign 2023",
  "url": "https://example.com/nswf-campaign",
  "author": "Jane Smith",
  "publisher": "Environmental Weekly",
  "publication_date": "2023-06-15T00:00:00Z",
  "source_type": "magazine",
  "source_tier": "tier_b",
  "independence": "independent",
  "description": "Article about NSWF's noise pollution awareness campaign",
  "full_text": "Full article text here...",
  "notes": "Reliable source with detailed coverage"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "title": "NSWF Noise Pollution Campaign 2023",
  "url": "https://example.com/nswf-campaign",
  "author": "Jane Smith",
  "publisher": "Environmental Weekly",
  "publication_date": "2023-06-15T00:00:00Z",
  "source_type": "magazine",
  "source_tier": "tier_b",
  "independence": "independent",
  "reliability_score": 0.0,
  "description": "Article about NSWF's noise pollution awareness campaign",
  "notes": "Reliable source with detailed coverage",
  "created_at": "2026-08-18T10:30:00Z",
  "updated_at": "2026-08-18T10:30:00Z"
}
```

### List Sources

**Endpoint**: `GET /sources`

**Query Parameters**:
- `skip`: Number of sources to skip (default: 0)
- `limit`: Number of sources to return (default: 50)
- `source_tier`: Filter by tier (tier_a, tier_b, tier_c)
- `independence`: Filter by independence (independent, primary)

**Response** (200 OK):
```json
{
  "items": [
    {
      "id": 1,
      "title": "NSWF Noise Pollution Campaign 2023",
      "url": "https://example.com/nswf-campaign",
      ...
    }
  ],
  "total": 32,
  "skip": 0,
  "limit": 50
}
```

### Get Source by ID

**Endpoint**: `GET /sources/{source_id}`

**Response** (200 OK): Full source object

### Update Source

**Endpoint**: `PUT /sources/{source_id}`

**Request**: Partial source object with fields to update

**Response** (200 OK): Updated source object

### Delete Source

**Endpoint**: `DELETE /sources/{source_id}`

**Response** (204 No Content)

## Claims API (Phase 3+)

### Create Claim

**Endpoint**: `POST /claims`

**Request**:
```json
{
  "claim_text": "NSWF conducted a noise pollution awareness campaign in Delhi",
  "category": "Noise Pollution Awareness",
  "description": "Campaign focused on raising awareness about noise pollution",
  "evidence_excerpt": "The campaign included public awareness sessions...",
  "researcher_notes": "Verified through multiple independent sources"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "claim_text": "NSWF conducted a noise pollution awareness campaign in Delhi",
  "category": "Noise Pollution Awareness",
  "verification_status": "unverified",
  "confidence_score": 0.0,
  "description": "Campaign focused on raising awareness about noise pollution",
  "evidence_excerpt": "The campaign included public awareness sessions...",
  "researcher_notes": "Verified through multiple independent sources",
  "created_at": "2026-08-18T10:30:00Z",
  "updated_at": "2026-08-18T10:30:00Z"
}
```

### Verify Claim

**Endpoint**: `PUT /claims/{claim_id}`

**Request**:
```json
{
  "verification_status": "verified",
  "confidence_score": 95.0
}
```

**Response** (200 OK): Updated claim object

### List Claims

**Endpoint**: `GET /claims`

**Query Parameters**:
- `skip`: Number of claims to skip
- `limit`: Number of claims to return
- `verification_status`: Filter by status (verified, unverified, etc.)
- `category`: Filter by category

**Response** (200 OK): List of claims with pagination

## Citations API (Phase 3+)

### Create Citation

**Endpoint**: `POST /citations`

**Request**:
```json
{
  "claim_id": 1,
  "citation_format": "wikipedia",
  "citation_text": "{{cite news |last=Smith |first=Jane |title=NSWF Campaign |work=Environmental Weekly |date=2023-06-15 |url=https://example.com}}",
  "last_name": "Smith",
  "first_name": "Jane",
  "title": "NSWF Noise Pollution Campaign 2023",
  "work": "Environmental Weekly",
  "publication_date": "2023-06-15T00:00:00Z",
  "url": "https://example.com/nswf-campaign"
}
```

**Response** (201 Created): Citation object

### List Citations

**Endpoint**: `GET /citations`

**Query Parameters**:
- `claim_id`: Filter by claim ID
- `citation_format`: Filter by format (wikipedia, chicago, apa, mla)

**Response** (200 OK): List of citations

## Articles API (Phase 4+)

### Create Article Version

**Endpoint**: `POST /articles`

**Request**:
```json
{
  "title": "Nisarg Srishti Welfare Foundation",
  "version_name": "Draft v1",
  "content": "# Nisarg Srishti Welfare Foundation\n\n## Introduction\n..."
}
```

**Response** (201 Created): Article object with version number

### Generate Wikipedia Draft

**Endpoint**: `POST /articles/generate-draft`

**Request**:
```json
{
  "verified_claims_only": true,
  "include_media": true
}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "version_number": 1,
  "content": "Generated Wikipedia-style article...",
  "wikitext_format": "Wikitext version...",
  "verified_claims_count": 61,
  "total_claims_count": 86,
  "citation_coverage": 74.0
}
```

### Check Wikipedia Compliance

**Endpoint**: `POST /articles/{article_id}/check-compliance`

**Response** (200 OK):
```json
{
  "article_id": 1,
  "neutrality_score": 92,
  "verifiability_score": 87,
  "compliance_score": 82,
  "issues": [
    {
      "type": "unsupported_claim",
      "line": 15,
      "message": "Claim lacks supporting citation",
      "suggestion": "Add citation or remove claim"
    }
  ],
  "recommendations": [
    "Verify all statements have independent sources",
    "Add missing citations"
  ]
}
```

### Export Article

**Endpoint**: `POST /articles/{article_id}/export`

**Query Parameters**:
- `format`: Export format (pdf, docx, markdown, wikitext, csv)

**Response**: File download (binary)

## Media API (Phase 6+)

### Upload Media

**Endpoint**: `POST /media/upload`

**Request**: multipart/form-data
```
file: <binary_file>
title: "Campaign Photo"
description: "Photo from awareness campaign"
location: "Delhi"
photographer: "John Doe"
copyright_owner: "NSWF"
license_type: "organization_owned"
```

**Response** (201 Created):
```json
{
  "id": 1,
  "title": "Campaign Photo",
  "file_path": "/uploads/campaign_photo_2024.jpg",
  "file_type": "image",
  "mime_type": "image/jpeg",
  "file_size": 2048576,
  "resolution": "1920x1080",
  "readiness_status": "needs_metadata",
  "copyright_owner": "NSWF",
  "license_type": "organization_owned",
  "created_at": "2026-08-18T10:30:00Z"
}
```

### List Media Assets

**Endpoint**: `GET /media`

**Query Parameters**:
- `file_type`: Filter by type (image, document, video)
- `readiness_status`: Filter by readiness
- `skip`: Pagination
- `limit`: Pagination

**Response** (200 OK): List of media assets

## Dashboard API (Phase 2+)

### Get Dashboard Metrics

**Endpoint**: `GET /dashboard/metrics`

**Response** (200 OK):
```json
{
  "total_sources": 32,
  "independent_sources": 14,
  "primary_sources": 18,
  "verified_sources": 24,
  "total_claims": 86,
  "verified_claims": 61,
  "unverified_claims": 18,
  "media_assets": 27,
  "citation_coverage": 74.0,
  "article_readiness": 68.0,
  "compliance_score": 82.0
}
```

### Get Source Statistics

**Endpoint**: `GET /dashboard/source-stats`

**Response** (200 OK):
```json
{
  "tier_a_count": 8,
  "tier_b_count": 6,
  "tier_c_count": 18,
  "independent_count": 14,
  "primary_count": 18
}
```

### Get Claim Statistics

**Endpoint**: `GET /dashboard/claim-stats`

**Response** (200 OK):
```json
{
  "verified_count": 61,
  "partially_verified_count": 12,
  "unverified_count": 13,
  "needs_review_count": 0,
  "conflicting_sources_count": 0
}
```

## Error Responses

All error responses follow this format:

```json
{
  "detail": "Error message describing what went wrong",
  "status_code": 400
}
```

### Common HTTP Status Codes

- **200 OK**: Request succeeded
- **201 Created**: Resource created successfully
- **204 No Content**: Successful request with no content to return
- **400 Bad Request**: Invalid request parameters
- **401 Unauthorized**: Authentication required or failed
- **403 Forbidden**: User lacks permission
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Server error

## Rate Limiting

Rate limiting will be implemented in Phase 2+. No limits currently in Phase 1.

## Pagination

List endpoints support pagination:

```json
{
  "items": [...],
  "total": 100,
  "skip": 0,
  "limit": 50
}
```

## Versioning

API version is specified in the URL: `/api/v1/`

Future versions will use `/api/v2/`, etc.

## Webhooks

Webhooks will be implemented in Phase 7+ for export notifications.

## Rate Limiting

Currently no rate limiting. Will be implemented in Phase 2+.

## Support

For API issues:
1. Check Swagger documentation: http://localhost:8000/docs
2. Review error messages carefully
3. Check authentication token validity
4. Verify request format matches schema

---

**Last Updated**: 2026-08-18
**Status**: Phase 1 - Authentication & Foundation APIs Complete
