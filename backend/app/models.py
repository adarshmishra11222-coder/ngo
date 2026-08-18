"""
SQLAlchemy ORM Models for NSWF Wikipedia Readiness Platform.
Defines database schema and relationships.
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Float, ForeignKey, Enum, Table, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
import enum
from app.database import Base


# ============================================================================
# ENUMS
# ============================================================================

class UserRole(str, enum.Enum):
    """User roles in the system."""
    ADMIN = "admin"
    RESEARCHER = "researcher"
    EDITOR = "editor"
    REVIEWER = "reviewer"
    VIEWER = "viewer"


class SourceType(str, enum.Enum):
    """Types of sources."""
    NEWSPAPER = "newspaper"
    MAGAZINE = "magazine"
    ACADEMIC_PAPER = "academic_paper"
    GOVERNMENT_DOCUMENT = "government_document"
    NGO_REPORT = "ngo_report"
    BOOK = "book"
    WEBSITE = "website"
    SOCIAL_MEDIA = "social_media"
    PRESS_RELEASE = "press_release"
    INTERVIEW = "interview"
    VIDEO = "video"
    OTHER = "other"


class SourceTier(str, enum.Enum):
    """Source reliability tier."""
    TIER_A = "tier_a"  # Reputable newspapers, academic publications, established magazines
    TIER_B = "tier_b"  # Local newspapers, regional publications, established online platforms
    TIER_C = "tier_c"  # Primary sources, self-published, NSWF official materials


class SourceIndependence(str, enum.Enum):
    """Source independence classification."""
    INDEPENDENT = "independent"  # Secondary source
    PRIMARY = "primary"  # Organization-created


class VerificationStatus(str, enum.Enum):
    """Claim verification status."""
    VERIFIED = "verified"
    PARTIALLY_VERIFIED = "partially_verified"
    UNVERIFIED = "unverified"
    CONFLICTING_SOURCES = "conflicting_sources"
    NEEDS_REVIEW = "needs_review"


class MediaReadinessStatus(str, enum.Enum):
    """Media asset readiness status."""
    READY = "ready"
    NEEDS_METADATA = "needs_metadata"
    NEEDS_COPYRIGHT_VERIFICATION = "needs_copyright_verification"
    NOT_SUITABLE = "not_suitable"


class LicenseType(str, enum.Enum):
    """License types for media."""
    PUBLIC_DOMAIN = "public_domain"
    CREATIVE_COMMONS = "creative_commons"
    PERMISSION_OBTAINED = "permission_obtained"
    ORGANIZATION_OWNED = "organization_owned"
    UNKNOWN = "unknown"
    COPYRIGHT_RESTRICTED = "copyright_restricted"


# ============================================================================
# USER & AUTHENTICATION
# ============================================================================

class User(Base):
    """User account model."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.VIEWER, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    is_verified = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    created_sources = relationship("Source", back_populates="created_by_user")
    created_claims = relationship("Claim", back_populates="created_by_user")
    created_articles = relationship("Article", back_populates="created_by_user")
    verifications = relationship("VerificationLog", back_populates="verified_by_user")
    reviews = relationship("Review", back_populates="reviewer")
    research_notes = relationship("ResearchNote", back_populates="created_by_user")


# ============================================================================
# ORGANIZATION
# ============================================================================

class Organization(Base):
    """Organization profile (NSWF)."""
    __tablename__ = "organizations"
    
    id = Column(Integer, primary_key=True, index=True)
    official_name = Column(String(255), nullable=False, unique=True, index=True)
    abbreviation = Column(String(50), nullable=True, unique=True, index=True)
    description = Column(Text, nullable=True)
    organization_type = Column(String(100), nullable=True)
    founded_date = Column(DateTime(timezone=True), nullable=True)
    founder = Column(String(255), nullable=True)
    headquarters = Column(String(255), nullable=True)
    website = Column(String(500), nullable=True)
    mission = Column(Text, nullable=True)
    vision = Column(Text, nullable=True)
    areas_of_work = Column(JSON, nullable=True)  # List of work areas
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Verification metadata
    organization_overview_source = Column(String(500), nullable=True)
    organization_overview_verification_status = Column(
        Enum(VerificationStatus), 
        default=VerificationStatus.UNVERIFIED
    )
    
    # Relationships
    programs = relationship("Program", back_populates="organization")
    collaborations = relationship("Collaboration", back_populates="organization")
    events = relationship("Event", back_populates="organization")
    media_assets = relationship("MediaAsset", back_populates="organization")


# ============================================================================
# SOURCES
# ============================================================================

class Source(Base):
    """Research source model."""
    __tablename__ = "sources"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False, index=True)
    url = Column(String(1000), nullable=True, unique=True, index=True)
    author = Column(String(255), nullable=True)
    publisher = Column(String(255), nullable=True)
    publication_date = Column(DateTime(timezone=True), nullable=True)
    access_date = Column(DateTime(timezone=True), nullable=True)
    source_type = Column(Enum(SourceType), default=SourceType.OTHER, nullable=False)
    source_tier = Column(Enum(SourceTier), default=SourceTier.TIER_C, nullable=False)
    independence = Column(Enum(SourceIndependence), default=SourceIndependence.PRIMARY, nullable=False)
    reliability_score = Column(Float, default=0.0, nullable=False)  # 0-100
    description = Column(Text, nullable=True)
    full_text = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)
    
    created_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    created_by_user = relationship("User", back_populates="created_sources")
    claims = relationship("Claim", secondary="claim_sources", back_populates="sources")
    research_notes = relationship("ResearchNote", back_populates="source")


# ============================================================================
# CLAIMS
# ============================================================================

class Claim(Base):
    """Factual claim extracted from sources."""
    __tablename__ = "claims"
    
    id = Column(Integer, primary_key=True, index=True)
    claim_text = Column(Text, nullable=False)
    category = Column(String(100), nullable=True, index=True)
    verification_status = Column(
        Enum(VerificationStatus), 
        default=VerificationStatus.UNVERIFIED,
        nullable=False,
        index=True
    )
    confidence_score = Column(Float, default=0.0, nullable=False)  # 0-100
    description = Column(Text, nullable=True)
    evidence_excerpt = Column(Text, nullable=True)
    researcher_notes = Column(Text, nullable=True)
    
    created_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    created_by_user = relationship("User", back_populates="created_claims")
    sources = relationship("Source", secondary="claim_sources", back_populates="claims")
    citations = relationship("Citation", back_populates="claim")
    verifications = relationship("VerificationLog", back_populates="claim")


# Many-to-Many relationship table
claim_sources = Table(
    "claim_sources",
    Base.metadata,
    Column("claim_id", Integer, ForeignKey("claims.id", ondelete="CASCADE"), primary_key=True),
    Column("source_id", Integer, ForeignKey("sources.id", ondelete="CASCADE"), primary_key=True),
)


# ============================================================================
# CITATIONS
# ============================================================================

class Citation(Base):
    """Formatted citations for claims."""
    __tablename__ = "citations"
    
    id = Column(Integer, primary_key=True, index=True)
    claim_id = Column(Integer, ForeignKey("claims.id", ondelete="CASCADE"), nullable=False)
    citation_format = Column(String(50), default="wikipedia", nullable=False)  # wikipedia, chicago, apa, mla
    citation_text = Column(Text, nullable=False)
    last_name = Column(String(255), nullable=True)
    first_name = Column(String(255), nullable=True)
    title = Column(String(500), nullable=True)
    work = Column(String(500), nullable=True)
    publisher = Column(String(255), nullable=True)
    publication_date = Column(DateTime(timezone=True), nullable=True)
    access_date = Column(DateTime(timezone=True), nullable=True)
    url = Column(String(1000), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    claim = relationship("Claim", back_populates="citations")


# ============================================================================
# ARTICLES
# ============================================================================

class Article(Base):
    """Wikipedia article versions."""
    __tablename__ = "articles"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), default="Nisarg Srishti Welfare Foundation", nullable=False)
    version_number = Column(Integer, default=1, nullable=False, index=True)
    version_name = Column(String(100), nullable=True)  # "Draft v1", "Final Review", etc.
    content = Column(Text, nullable=False)
    status = Column(String(50), default="draft", nullable=False)  # draft, review, final
    verified_claims_count = Column(Integer, default=0, nullable=False)
    total_claims_count = Column(Integer, default=0, nullable=False)
    citation_coverage = Column(Float, default=0.0, nullable=False)  # 0-100
    neutrality_score = Column(Float, default=0.0, nullable=False)  # 0-100
    verifiability_score = Column(Float, default=0.0, nullable=False)  # 0-100
    compliance_score = Column(Float, default=0.0, nullable=False)  # 0-100
    wikitext_format = Column(Text, nullable=True)
    
    created_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    created_by_user = relationship("User", back_populates="created_articles")
    sections = relationship("ArticleSection", back_populates="article")
    reviews = relationship("Review", back_populates="article")


class ArticleSection(Base):
    """Sections within an article."""
    __tablename__ = "article_sections"
    
    id = Column(Integer, primary_key=True, index=True)
    article_id = Column(Integer, ForeignKey("articles.id", ondelete="CASCADE"), nullable=False)
    section_name = Column(String(255), nullable=False)  # "Introduction", "Mission", etc.
    content = Column(Text, nullable=True)
    order = Column(Integer, nullable=False)  # For ordering sections
    has_unsupported_claims = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    article = relationship("Article", back_populates="sections")


# ============================================================================
# MEDIA
# ============================================================================

class MediaAsset(Base):
    """Photographs and documents with metadata."""
    __tablename__ = "media_assets"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    file_path = Column(String(500), nullable=False, unique=True)
    file_type = Column(String(50), nullable=False)  # image, document, video
    file_size = Column(Integer, nullable=False)
    mime_type = Column(String(100), nullable=False)
    resolution = Column(String(50), nullable=True)  # e.g., "1920x1080"
    capture_date = Column(DateTime(timezone=True), nullable=True)
    location = Column(String(255), nullable=True)
    photographer = Column(String(255), nullable=True)
    copyright_owner = Column(String(255), nullable=True)
    license_type = Column(Enum(LicenseType), default=LicenseType.UNKNOWN, nullable=False)
    permission_status = Column(String(100), nullable=True)  # "obtained", "pending", "denied"
    readiness_status = Column(
        Enum(MediaReadinessStatus), 
        default=MediaReadinessStatus.NEEDS_METADATA,
        nullable=False
    )
    related_article_section = Column(String(255), nullable=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=True)
    is_duplicate = Column(Boolean, default=False, nullable=False)
    quality_issues = Column(JSON, nullable=True)  # List of issues: blurriness, low resolution, etc.
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    organization = relationship("Organization", back_populates="media_assets")


# ============================================================================
# EVENTS & PROGRAMS
# ============================================================================

class Event(Base):
    """Timeline events and campaigns."""
    __tablename__ = "events"
    
    id = Column(Integer, primary_key=True, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    event_date = Column(DateTime(timezone=True), nullable=False, index=True)
    location = Column(String(255), nullable=True)
    event_type = Column(String(100), nullable=True)  # campaign, event, initiative, etc.
    is_verified = Column(Boolean, default=False, nullable=False)
    source_reference = Column(String(500), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    # Relationships
    organization = relationship("Organization", back_populates="events")


class Program(Base):
    """NSWF programs and initiatives."""
    __tablename__ = "programs"
    
    id = Column(Integer, primary_key=True, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), nullable=True)  # noise pollution, sustainability, etc.
    launch_date = Column(DateTime(timezone=True), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    impact_metrics = Column(JSON, nullable=True)
    is_verified = Column(Boolean, default=False, nullable=False)
    source_reference = Column(String(500), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    organization = relationship("Organization", back_populates="programs")


class Collaboration(Base):
    """Collaborations and partnerships."""
    __tablename__ = "collaborations"
    
    id = Column(Integer, primary_key=True, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    partner_name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    collaboration_type = Column(String(100), nullable=True)
    start_date = Column(DateTime(timezone=True), nullable=True)
    end_date = Column(DateTime(timezone=True), nullable=True)
    is_current = Column(Boolean, default=True, nullable=False)
    is_independently_verified = Column(Boolean, default=False, nullable=False)
    source_reference = Column(String(500), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    organization = relationship("Organization", back_populates="collaborations")


# ============================================================================
# VERIFICATION & REVIEWS
# ============================================================================

class VerificationLog(Base):
    """Audit trail for verification actions."""
    __tablename__ = "verification_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    claim_id = Column(Integer, ForeignKey("claims.id", ondelete="CASCADE"), nullable=False)
    verified_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    verification_status = Column(Enum(VerificationStatus), nullable=False)
    notes = Column(Text, nullable=True)
    evidence_summary = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    # Relationships
    claim = relationship("Claim", back_populates="verifications")
    verified_by_user = relationship("User", back_populates="verifications")


class Review(Base):
    """Article reviews and feedback."""
    __tablename__ = "reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    article_id = Column(Integer, ForeignKey("articles.id", ondelete="CASCADE"), nullable=False)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(String(50), nullable=False)  # pending, approved, rejected, revision_needed
    comments = Column(Text, nullable=True)
    issues_found = Column(JSON, nullable=True)  # List of issues
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    article = relationship("Article", back_populates="reviews")
    reviewer = relationship("User", back_populates="reviews")


# ============================================================================
# RESEARCH NOTES
# ============================================================================

class ResearchNote(Base):
    """Research notes and researcher comments."""
    __tablename__ = "research_notes"
    
    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey("sources.id", ondelete="CASCADE"), nullable=False)
    created_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    note_text = Column(Text, nullable=False)
    is_important = Column(Boolean, default=False, nullable=False)
    tags = Column(JSON, nullable=True)  # List of tags
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    source = relationship("Source", back_populates="research_notes")
    created_by_user = relationship("User", back_populates="research_notes")
