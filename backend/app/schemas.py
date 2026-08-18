"""
Pydantic schemas for request/response validation.
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Any
from datetime import datetime
from app.models import UserRole, VerificationStatus, SourceType, SourceTier, SourceIndependence


# ============================================================================
# USER SCHEMAS
# ============================================================================

class UserCreate(BaseModel):
    """Schema for creating a new user."""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    full_name: str = Field(..., min_length=1, max_length=255)
    password: str = Field(..., min_length=8)


class UserLogin(BaseModel):
    """Schema for user login."""
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """Schema for token response."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user_id: int
    username: str
    role: UserRole


class RefreshTokenRequest(BaseModel):
    """Schema for refresh token request."""
    refresh_token: str


class UserResponse(BaseModel):
    """Schema for user response."""
    id: int
    email: str
    username: str
    full_name: str
    role: UserRole
    is_active: bool
    is_verified: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# SOURCE SCHEMAS
# ============================================================================

class SourceCreate(BaseModel):
    """Schema for creating a source."""
    title: str = Field(..., min_length=1, max_length=500)
    url: Optional[str] = Field(None, max_length=1000)
    author: Optional[str] = Field(None, max_length=255)
    publisher: Optional[str] = Field(None, max_length=255)
    publication_date: Optional[datetime] = None
    access_date: Optional[datetime] = None
    source_type: SourceType
    source_tier: SourceTier
    independence: SourceIndependence
    description: Optional[str] = None
    full_text: Optional[str] = None
    notes: Optional[str] = None


class SourceUpdate(BaseModel):
    """Schema for updating a source."""
    title: Optional[str] = None
    url: Optional[str] = None
    author: Optional[str] = None
    publisher: Optional[str] = None
    publication_date: Optional[datetime] = None
    access_date: Optional[datetime] = None
    source_type: Optional[SourceType] = None
    source_tier: Optional[SourceTier] = None
    independence: Optional[SourceIndependence] = None
    reliability_score: Optional[float] = None
    description: Optional[str] = None
    full_text: Optional[str] = None
    notes: Optional[str] = None


class SourceResponse(BaseModel):
    """Schema for source response."""
    id: int
    title: str
    url: Optional[str]
    author: Optional[str]
    publisher: Optional[str]
    publication_date: Optional[datetime]
    access_date: Optional[datetime]
    source_type: SourceType
    source_tier: SourceTier
    independence: SourceIndependence
    reliability_score: float
    description: Optional[str]
    notes: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# CLAIM SCHEMAS
# ============================================================================

class ClaimCreate(BaseModel):
    """Schema for creating a claim."""
    claim_text: str = Field(..., min_length=1)
    category: Optional[str] = None
    description: Optional[str] = None
    evidence_excerpt: Optional[str] = None
    researcher_notes: Optional[str] = None


class ClaimUpdate(BaseModel):
    """Schema for updating a claim."""
    claim_text: Optional[str] = None
    category: Optional[str] = None
    verification_status: Optional[VerificationStatus] = None
    confidence_score: Optional[float] = None
    description: Optional[str] = None
    evidence_excerpt: Optional[str] = None
    researcher_notes: Optional[str] = None


class ClaimResponse(BaseModel):
    """Schema for claim response."""
    id: int
    claim_text: str
    category: Optional[str]
    verification_status: VerificationStatus
    confidence_score: float
    description: Optional[str]
    evidence_excerpt: Optional[str]
    researcher_notes: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# CITATION SCHEMAS
# ============================================================================

class CitationCreate(BaseModel):
    """Schema for creating a citation."""
    claim_id: int
    citation_format: str = "wikipedia"
    citation_text: str
    last_name: Optional[str] = None
    first_name: Optional[str] = None
    title: Optional[str] = None
    work: Optional[str] = None
    publisher: Optional[str] = None
    publication_date: Optional[datetime] = None
    access_date: Optional[datetime] = None
    url: Optional[str] = None


class CitationResponse(BaseModel):
    """Schema for citation response."""
    id: int
    claim_id: int
    citation_format: str
    citation_text: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# ARTICLE SCHEMAS
# ============================================================================

class ArticleCreate(BaseModel):
    """Schema for creating an article."""
    title: str = "Nisarg Srishti Welfare Foundation"
    version_name: Optional[str] = None
    content: str


class ArticleUpdate(BaseModel):
    """Schema for updating an article."""
    content: Optional[str] = None
    status: Optional[str] = None
    verified_claims_count: Optional[int] = None
    total_claims_count: Optional[int] = None
    citation_coverage: Optional[float] = None
    neutrality_score: Optional[float] = None
    verifiability_score: Optional[float] = None
    compliance_score: Optional[float] = None


class ArticleResponse(BaseModel):
    """Schema for article response."""
    id: int
    title: str
    version_number: int
    version_name: Optional[str]
    status: str
    verified_claims_count: int
    total_claims_count: int
    citation_coverage: float
    neutrality_score: float
    verifiability_score: float
    compliance_score: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# MEDIA SCHEMAS
# ============================================================================

class MediaUploadResponse(BaseModel):
    """Schema for media upload response."""
    id: int
    title: str
    file_path: str
    file_type: str
    mime_type: str
    file_size: int
    readiness_status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# DASHBOARD SCHEMAS
# ============================================================================

class DashboardMetrics(BaseModel):
    """Schema for dashboard metrics."""
    total_sources: int
    independent_sources: int
    primary_sources: int
    verified_sources: int
    total_claims: int
    verified_claims: int
    unverified_claims: int
    media_assets: int
    citation_coverage: float
    article_readiness: float
    compliance_score: float


class SourceStats(BaseModel):
    """Schema for source statistics."""
    tier_a_count: int
    tier_b_count: int
    tier_c_count: int
    independent_count: int
    primary_count: int


class ClaimStats(BaseModel):
    """Schema for claim statistics."""
    verified_count: int
    partially_verified_count: int
    unverified_count: int
    needs_review_count: int
    conflicting_sources_count: int


# ============================================================================
# ERROR SCHEMAS
# ============================================================================

class ErrorResponse(BaseModel):
    """Schema for error responses."""
    detail: str
    status_code: int
    timestamp: datetime = Field(default_factory=datetime.utcnow)
