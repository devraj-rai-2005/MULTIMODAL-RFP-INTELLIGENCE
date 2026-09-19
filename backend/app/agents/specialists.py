from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from app.agents.base_agent import BaseAgent
from app.models.enums import RequirementDomain, ComplianceStatus, RiskLevel
from app.schemas.agent_schemas import RawRequirementItem, SpecialistAnalysisOutput, CitationEvidence
from app.services.knowledge_service import knowledge_service


class BaseSpecialistAgent(BaseAgent):
    domain: RequirementDomain

    async def analyze_requirement(
        self,
        db: AsyncSession,
        req: RawRequirementItem,
    ) -> SpecialistAnalysisOutput:
        # 1. Retrieve citation evidence from pgvector knowledge base
        evidence_chunks = await knowledge_service.search_relevant_chunks(
            db=db,
            query=f"{req.description} {req.original_text}",
            category_filter=self.domain.value,
            top_k=3,
        )

        formatted_evidence = "\n\n".join(
            [
                f"[Doc: {c['doc_title']} | Chunk: {c['chunk_id']} | Page: {c['page_number']}]\n{c['content']}"
                for c in evidence_chunks
            ]
        )

        prompt = f"""
REQUIREMENT TO EVALUATE:
Code: {req.req_code}
Description: {req.description}
Source Text: {req.original_text}

VERIFIED ENTERPRISE KNOWLEDGE CONTEXT:
{formatted_evidence if formatted_evidence else "No direct matching knowledge found."}

TASK:
1. Determine if our enterprise capabilities are COMPLIANT, PARTIALLY_COMPLIANT, or NON_COMPLIANT.
2. Determine the RISK_LEVEL (LOW, MEDIUM, HIGH, CRITICAL).
3. Draft a precise, winning solution response narrative citing the retrieved knowledge chunks.
4. Return exact citation objects with doc_id, chunk_id, doc_title, quote, and similarity_score.
"""
        result = await self.generate_structured(prompt=prompt, response_schema=SpecialistAnalysisOutput)

        # Inject citation metadata from retrieved chunks if the model matched quotes
        citations_built = []
        for c in evidence_chunks:
            citations_built.append(
                CitationEvidence(
                    doc_id=c["document_id"],
                    chunk_id=c["chunk_id"],
                    doc_title=c["doc_title"],
                    quote=c["content"][:200] + "...",
                    similarity_score=round(c["score"], 4),
                )
            )
        result.citations = citations_built
        return result


class SecurityComplianceAgent(BaseSpecialistAgent):
    domain = RequirementDomain.SECURITY_COMPLIANCE

    def __init__(self):
        system_prompt = (
            "You are the Principal Information Security and Compliance Officer. "
            "Evaluate requirements against SOC 2 Type II, ISO 27001, FIPS 140-3, encryption at rest/in transit, "
            "and identity frameworks. Prioritize verifiable factual commitments. Identify strict risk surfaces."
        )
        super().__init__(name="SecurityComplianceAgent", system_prompt=system_prompt)


class CloudArchitectureAgent(BaseSpecialistAgent):
    domain = RequirementDomain.CLOUD_ARCHITECTURE

    def __init__(self):
        system_prompt = (
            "You are the Principal Enterprise Cloud Architect. "
            "Evaluate requirements regarding high availability, RTO/RPO targets, multi-region deployments, "
            "Kubernetes container orchestration, networking VPC peering, and database latency/failover guarantees."
        )
        super().__init__(name="CloudArchitectureAgent", system_prompt=system_prompt)


class PricingSLAAgent(BaseSpecialistAgent):
    domain = RequirementDomain.PRICING_SLA

    def __init__(self):
        system_prompt = (
            "You are the Commercial Director and SLA Contract Specialist. "
            "Evaluate uptime tiers (e.g. 99.99%), credit remedies, incident response latency, TAM support "
            "entitlements, and commercial rates. Flag any non-standard liability or penalties as HIGH risk."
        )
        super().__init__(name="PricingSLAAgent", system_prompt=system_prompt)