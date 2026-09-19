import uuid
from typing import List, Optional
from sqlalchemy import String, Text, ForeignKey, Enum as SQLEnum, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from pgvector.sqlalchemy import Vector

from app.db.base import Base
from app.models.enums import RFPStatus, RequirementDomain, ComplianceStatus, RiskLevel


class RFP(Base):
    __tablename__ = "rfps"

    uuid: Mapped[str] = mapped_column(String(36), default=lambda: str(uuid.uuid4()), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    client_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    file_path: Mapped[str] = mapped_column(String(500), nullable=False)
    file_type: Mapped[str] = mapped_column(String(20), nullable=False)  # pdf, docx
    status: Mapped[RFPStatus] = mapped_column(
        SQLEnum(RFPStatus), default=RFPStatus.UPLOADED, nullable=False, index=True
    )
    metadata_info: Mapped[dict] = mapped_column(JSON, default=dict)

    # Relationships
    sections: Mapped[List["RFPSection"]] = relationship(back_populates="rfp", cascade="all, delete-orphan")
    requirements: Mapped[List["RFPRequirement"]] = relationship(back_populates="rfp", cascade="all, delete-orphan")
    proposals: Mapped[List["ProposalDraft"]] = relationship(back_populates="rfp", cascade="all, delete-orphan")


class RFPSection(Base):
    __tablename__ = "rfp_sections"

    rfp_id: Mapped[int] = mapped_column(ForeignKey("rfps.id", ondelete="CASCADE"), nullable=False, index=True)
    section_index: Mapped[int] = mapped_column(nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    page_number: Mapped[Optional[int]] = mapped_column(nullable=True)
    embedding: Mapped[Optional[List[float]]] = mapped_column(Vector(3072), nullable=True)

    rfp: Mapped["RFP"] = relationship(back_populates="sections")


class RFPRequirement(Base):
    __tablename__ = "rfp_requirements"

    rfp_id: Mapped[int] = mapped_column(ForeignKey("rfps.id", ondelete="CASCADE"), nullable=False, index=True)
    req_code: Mapped[str] = mapped_column(String(50), nullable=False, index=True)  # e.g. SEC-001, CLD-004
    domain: Mapped[RequirementDomain] = mapped_column(SQLEnum(RequirementDomain), nullable=False, index=True)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    original_text: Mapped[str] = mapped_column(Text, nullable=False)
    page_number: Mapped[Optional[int]] = mapped_column(nullable=True)

    # Agent evaluation output
    compliance_status: Mapped[ComplianceStatus] = mapped_column(
        SQLEnum(ComplianceStatus), default=ComplianceStatus.COMPLIANT, nullable=False
    )
    risk_level: Mapped[RiskLevel] = mapped_column(
        SQLEnum(RiskLevel), default=RiskLevel.LOW, nullable=False
    )
    solution_narrative: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    evidence_citations: Mapped[list] = mapped_column(JSON, default=list)  # List of {doc_id, chunk_id, quote, verified}
    is_verified: Mapped[bool] = mapped_column(default=False)

    rfp: Mapped["RFP"] = relationship(back_populates="requirements")