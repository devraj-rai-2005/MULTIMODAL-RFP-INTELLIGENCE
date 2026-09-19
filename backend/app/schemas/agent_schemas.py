from typing import List, Optional
from pydantic import BaseModel, Field
from app.models.enums import RequirementDomain, ComplianceStatus, RiskLevel


class RawRequirementItem(BaseModel):
    req_code: str = Field(description="Unique ID code, e.g. SEC-001, CLD-002, SLA-003")
    domain: RequirementDomain = Field(description="Target specialized domain")
    description: str = Field(description="Cleaned, actionable statement of the requirement")
    original_text: str = Field(description="Exact snippet from the document")
    page_number: Optional[int] = Field(default=None, description="Page number where requirement appeared")


class ExtractionOutput(BaseModel):
    client_name: Optional[str] = Field(default="Enterprise Client", description="Extracted name of the issuer")
    rfp_title: str = Field(description="Summary title of the RFP")
    requirements: List[RawRequirementItem] = Field(description="List of all extracted requirements")


class CitationEvidence(BaseModel):
    doc_id: int
    chunk_id: int
    doc_title: str
    quote: str
    similarity_score: float


class SpecialistAnalysisOutput(BaseModel):
    req_code: str
    compliance_status: ComplianceStatus
    risk_level: RiskLevel
    solution_narrative: str = Field(description="Direct, technical, citation-backed response proposal text")
    citations: List[CitationEvidence] = Field(default_factory=list)