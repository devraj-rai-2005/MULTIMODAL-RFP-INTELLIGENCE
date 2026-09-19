import datetime
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from app.agents.base_agent import BaseAgent
from app.agents.citation_verifier import citation_verifier
from app.models.enums import RFPStatus
from app.models.proposal import ProposalDraft
from app.schemas.agent_schemas import RawRequirementItem, SpecialistAnalysisOutput
from pydantic import BaseModel, Field


class ExecutiveSummaryOutput(BaseModel):
    executive_summary: str = Field(description="High-level commercial, technical, and compliance summary for C-suite")
    win_themes: List[str] = Field(description="3 to 5 core differentiators")


class ProposalGeneratorAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are the Chief Solutions Officer. You synthesize inputs from Security, Cloud Architecture, "
            "and SLA specialists into an authoritative, enterprise-grade proposal narrative."
        )
        super().__init__(name="ProposalGeneratorAgent", system_prompt=system_prompt)

    async def generate_executive_summary(
        self, client_name: str, rfp_title: str, specialist_analyses: List[SpecialistAnalysisOutput]
    ) -> ExecutiveSummaryOutput:
        analyses_summary = "\n".join(
            [f"Req [{a.req_code}]: Status={a.compliance_status.value} | Risk={a.risk_level.value}\n{a.solution_narrative}"
             for a in specialist_analyses]
        )
        prompt = f"""
CLIENT: {client_name}
RFP TITLE: {rfp_title}

SPECIALIST FINDINGS:
{analyses_summary}

TASK:
Generate a persuasive, risk-managed Executive Summary and strategic Win Themes for the final submission.
"""
        return await self.generate_structured(prompt=prompt, response_schema=ExecutiveSummaryOutput)


class ProposalService:
    def __init__(self):
        self.generator_agent = ProposalGeneratorAgent()

    async def compile_proposal(
        self,
        db: AsyncSession,
        rfp_id: int,
        client_name: str,
        rfp_title: str,
        requirements: List[RawRequirementItem],
        analyses: List[SpecialistAnalysisOutput],
    ) -> ProposalDraft:
        # 1. Audit citations
        compliance_matrix: List[Dict[str, Any]] = []
        risk_matrix: List[Dict[str, Any]] = []
        tech_sections: List[str] = []
        sec_sections: List[str] = []
        pricing_sections: List[str] = []

        for req, analysis in zip(requirements, analyses):
            # Run citation verification
            verification_checks = await citation_verifier.verify_citations(
                claim_narrative=analysis.solution_narrative,
                citations=analysis.citations,
            )
            is_verified = all(chk.is_supported for chk in verification_checks) if verification_checks else False

            compliance_matrix.append({
                "req_code": req.req_code,
                "domain": req.domain.value,
                "description": req.description,
                "compliance_status": analysis.compliance_status.value,
                "is_verified": is_verified,
            })

            risk_matrix.append({
                "req_code": req.req_code,
                "risk_level": analysis.risk_level.value,
                "domain": req.domain.value,
                "notes": req.description,
            })

            narrative_block = f"### Requirement {req.req_code}\n**Specification**: {req.description}\n\n**Solution**:\n{analysis.solution_narrative}\n"
            if req.domain.value == "CLOUD_ARCHITECTURE":
                tech_sections.append(narrative_block)
            elif req.domain.value == "SECURITY_COMPLIANCE":
                sec_sections.append(narrative_block)
            else:
                pricing_sections.append(narrative_block)

        # 2. Generate Executive Summary
        exec_out = await self.generator_agent.generate_executive_summary(
            client_name=client_name,
            rfp_title=rfp_title,
            specialist_analyses=analyses,
        )

        # 3. Assemble Full Markdown Document
        full_markdown = f"""# Enterprise Proposal: {rfp_title}
**Prepared For**: {client_name}  
**Date**: {datetime.date.today().isoformat()}  
**Status**: Ready for Human Approval  

---

## 1. Executive Summary
{exec_out.executive_summary}

### Strategic Differentiators
{chr(10).join([f"- {theme}" for theme in exec_out.win_themes])}

---

## 2. Technical & Cloud Architecture
{"".join(tech_sections) if tech_sections else "No cloud architecture requirements identified."}

---

## 3. Security, Governance & Compliance
{"".join(sec_sections) if sec_sections else "No security requirements identified."}

---

## 4. SLA & Commercial Framework
{"".join(pricing_sections) if pricing_sections else "Standard SLA schedules apply."}

---

## 5. Compliance Verification Matrix
| Requirement ID | Domain | Status | Source Verified |
|---|---|---|---|
""" + "\n".join([f"| {m['req_code']} | {m['domain']} | {m['compliance_status']} | {'YES' if m['is_verified'] else 'NO'} |" for m in compliance_matrix])

        # 4. Persist to DB
        draft = ProposalDraft(
            rfp_id=rfp_id,
            version=1,
            executive_summary=exec_out.executive_summary,
            technical_architecture="\n".join(tech_sections),
            security_compliance="\n".join(sec_sections),
            pricing_sla="\n".join(pricing_sections),
            risk_matrix=risk_matrix,
            compliance_matrix=compliance_matrix,
            markdown_content=full_markdown,
            status=RFPStatus.PENDING_HUMAN_APPROVAL,
        )
        db.add(draft)
        await db.commit()
        await db.refresh(draft)
        return draft


proposal_service = ProposalService()