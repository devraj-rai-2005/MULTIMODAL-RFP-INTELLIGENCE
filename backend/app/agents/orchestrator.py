import asyncio
from typing import List, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from app.agents.base_agent import BaseAgent
from app.agents.specialists import (
    SecurityComplianceAgent,
    CloudArchitectureAgent,
    PricingSLAAgent,
)
from app.models.enums import RequirementDomain
from app.schemas.agent_schemas import ExtractionOutput, RawRequirementItem, SpecialistAnalysisOutput


class RequirementExtractorAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are an Elite RFP Ingestion Specialist. Your mission is to parse RFP document sections "
            "and extract distinct, legally and technically actionable requirements. "
            "Categorize each into exactly one domain: "
            "SECURITY_COMPLIANCE, CLOUD_ARCHITECTURE, or PRICING_SLA. "
            "Assign deterministic unique identifiers (e.g. SEC-001, CLD-001, SLA-001)."
        )
        super().__init__(name="RequirementExtractorAgent", system_prompt=system_prompt)

    async def extract(self, document_text: str) -> ExtractionOutput:
        prompt = f"""Extract all formal RFP requirements from the following document sections:\n\n{document_text}"""
        return await self.generate_structured(prompt=prompt, response_schema=ExtractionOutput)

class AgentOrchestrator:
    """Sequential Extraction + Sequential Specialist Execution Pipeline"""

    def __init__(self):
        self.extractor = RequirementExtractorAgent()
        self.specialists: Dict[RequirementDomain, BaseAgent] = {
            RequirementDomain.SECURITY_COMPLIANCE: SecurityComplianceAgent(),
            RequirementDomain.CLOUD_ARCHITECTURE: CloudArchitectureAgent(),
            RequirementDomain.PRICING_SLA: PricingSLAAgent(),
        }

    async def run_extraction_pipeline(self, document_sections_text: str) -> ExtractionOutput:
        return await self.extractor.extract(document_sections_text)

    def _resolve_specialist(self, req: RawRequirementItem):
        """Resolves the specialist agent by domain enum or string matching."""
        domain_val = getattr(req, "domain", getattr(req, "category", None))

        if isinstance(domain_val, RequirementDomain):
            return self.specialists.get(domain_val)

        if isinstance(domain_val, str):
            for domain_enum in self.specialists:
                if domain_enum.value == domain_val or domain_enum.name == domain_val:
                    return self.specialists[domain_enum]

        return self.specialists[RequirementDomain.CLOUD_ARCHITECTURE]

    async def run_parallel_analysis(
        self, db: AsyncSession, requirements: List[RawRequirementItem]
    ) -> List[SpecialistAnalysisOutput]:
        results = []
        for req in requirements:
            specialist = self._resolve_specialist(req)
            # Pass req=req to match BaseSpecialistAgent.analyze_requirement signature
            analysis = await specialist.analyze_requirement(db=db, req=req)
            results.append(analysis)
            
        return results


orchestrator = AgentOrchestrator()