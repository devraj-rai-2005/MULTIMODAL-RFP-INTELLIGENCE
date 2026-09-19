import uuid
from typing import Optional
from sqlalchemy import String, Text, ForeignKey, JSON, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.enums import RFPStatus


class ProposalDraft(Base):
    __tablename__ = "proposal_drafts"

    uuid: Mapped[str] = mapped_column(String(36), default=lambda: str(uuid.uuid4()), unique=True, index=True)
    rfp_id: Mapped[int] = mapped_column(ForeignKey("rfps.id", ondelete="CASCADE"), nullable=False, index=True)
    version: Mapped[int] = mapped_column(default=1, nullable=False)
    executive_summary: Mapped[str] = mapped_column(Text, nullable=False)
    technical_architecture: Mapped[str] = mapped_column(Text, nullable=False)
    security_compliance: Mapped[str] = mapped_column(Text, nullable=False)
    pricing_sla: Mapped[str] = mapped_column(Text, nullable=False)
    risk_matrix: Mapped[list] = mapped_column(JSON, default=list)
    compliance_matrix: Mapped[list] = mapped_column(JSON, default=list)
    markdown_content: Mapped[str] = mapped_column(Text, nullable=False)
    pdf_artifact_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    docx_artifact_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)

    # Human-in-the-loop audit fields
    status: Mapped[RFPStatus] = mapped_column(
        SQLEnum(RFPStatus), default=RFPStatus.PENDING_HUMAN_APPROVAL, nullable=False
    )
    reviewer_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    approved_by: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    rfp: Mapped["RFP"] = relationship(back_populates="proposals")


class AgentExecutionLog(Base):
    __tablename__ = "agent_execution_logs"

    rfp_id: Mapped[int] = mapped_column(ForeignKey("rfps.id", ondelete="CASCADE"), nullable=False, index=True)
    agent_name: Mapped[str] = mapped_column(String(100), nullable=False)  # SecurityAgent, CloudAgent, etc.
    phase: Mapped[str] = mapped_column(String(50), nullable=False)  # ROUTING, ANALYSIS, CITATION_VERIFICATION
    status: Mapped[str] = mapped_column(String(50), nullable=False)  # STARTED, COMPLETED, FAILED
    input_payload: Mapped[dict] = mapped_column(JSON, default=dict)
    output_payload: Mapped[dict] = mapped_column(JSON, default=dict)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)