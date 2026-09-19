import asyncio
import os
from app.db.session import AsyncSessionLocal
from app.models.rfp import RFP
from app.models.enums import RFPStatus
from app.agents.orchestrator import orchestrator
from app.services.proposal_generator import proposal_service
from app.services.export_service import export_service

SAMPLE_RFP_TEXT = """
SECTION 4: ENTERPRISE SERVICE REQUIREMENTS
Client: Vanguard Financial Systems

4.1 Security Specifications
The cloud solution must provide FIPS 140-3 validated encryption at rest, support SAML 2.0 / Okta SSO,
and possess an active SOC 2 Type II attestation report.

4.2 Scalability & Uptime
The vendor must offer multi-region active-active deployment with automated failover yielding RTO < 15 minutes
and continuous 99.99% monthly availability SLA backed by contractual credit remedies.
"""


async def main():
    async with AsyncSessionLocal() as db:
        print("1. Creating RFP record in PostgreSQL...")
        rfp = RFP(
            title="Vanguard Cloud Platform RFP",
            client_name="Vanguard Financial Systems",
            file_path="mock://vanguard_rfp.pdf",
            file_type="pdf",
            status=RFPStatus.PARSING,
        )
        db.add(rfp)
        await db.commit()
        await db.refresh(rfp)

        print("2. Extracting requirements via SequentialAgent...")
        extracted = await orchestrator.run_extraction_pipeline(SAMPLE_RFP_TEXT)

        print("3. Executing Parallel Specialists with vector RAG search...")
        analyses = await orchestrator.run_parallel_analysis(
            db=db,
            requirements=extracted.requirements,
        )

        print("4. Verifying citations and compiling formal Proposal Draft...")
        proposal_draft = await proposal_service.compile_proposal(
            db=db,
            rfp_id=rfp.id,
            client_name=extracted.client_name or rfp.client_name,
            rfp_title=extracted.rfp_title,
            requirements=extracted.requirements,
            analyses=analyses,
        )

        print("5. Exporting PDF and DOCX artifacts...")
        prefix = f"proposal_rfp_{rfp.id}_v{proposal_draft.version}"
        docx_path = export_service.generate_docx(proposal_draft.markdown_content, prefix)
        pdf_path = export_service.generate_pdf(proposal_draft.markdown_content, prefix)

        # Update paths in database
        proposal_draft.docx_artifact_path = docx_path
        proposal_draft.pdf_artifact_path = pdf_path
        await db.commit()

        print("\nSUCCESS: Proposal Generation & Export Complete!")
        print(f" - Proposal Record ID: {proposal_draft.id}")
        print(f" - Status: {proposal_draft.status.value}")
        print(f" - Compliance Matrix Rows: {len(proposal_draft.compliance_matrix)}")
        print(f" - DOCX File ({os.path.getsize(docx_path)} bytes): {docx_path}")
        print(f" - PDF File ({os.path.getsize(pdf_path)} bytes): {pdf_path}")


if __name__ == "__main__":
    asyncio.run(main())