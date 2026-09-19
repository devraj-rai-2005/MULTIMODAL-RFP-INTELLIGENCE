from typing import List
from pydantic import BaseModel, Field
from app.agents.base_agent import BaseAgent
from app.schemas.agent_schemas import CitationEvidence


class CitationCheckResult(BaseModel):
    chunk_id: int
    is_supported: bool = Field(description="True if the claim is factual and directly backed by the document quote")
    confidence: float = Field(description="Score between 0.0 and 1.0 indicating adherence to ground truth")
    hallucination_flag: bool = Field(description="True if unsupported claims or fabrications are detected")
    audit_notes: str = Field(description="Detailed verification rationale")


class VerificationBatchOutput(BaseModel):
    results: List[CitationCheckResult]


class CitationVerifierAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are an incorruptible Citation Verification and Factuality Officer. "
            "Your sole function is to evaluate proposed RFP responses against exact source quotes. "
            "If an agent claims a metric, standard, or SLA tier that is NOT found in the quote, "
            "flag it immediately as hallucination_flag=True and is_supported=False."
        )
        super().__init__(name="CitationVerifierAgent", system_prompt=system_prompt)

    async def verify_citations(
        self,
        claim_narrative: str,
        citations: List[CitationEvidence],
    ) -> List[CitationCheckResult]:
        if not citations:
            return []

        formatted_quotes = "\n".join(
            [f"[Chunk ID: {c.chunk_id} | Doc: {c.doc_title}]\nSource Quote: {c.quote}" for c in citations]
        )

        prompt = f"""
PROPOSED NARRATIVE CLAIM:
{claim_narrative}

SOURCE CITATIONS AVAILABLE:
{formatted_quotes}

TASK:
Audit each citation chunk against the claim narrative. Check if the narrative accurately conveys 
the ground truth without exaggeration or unauthorized commitments.
"""
        result = await self.generate_structured(prompt=prompt, response_schema=VerificationBatchOutput)
        return result.results


citation_verifier = CitationVerifierAgent()