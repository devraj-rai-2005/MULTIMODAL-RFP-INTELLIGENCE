import asyncio
import os
from typing import List
from app.db.session import AsyncSessionLocal
from app.models.rfp import RFP
from app.models.enums import RFPStatus
from app.services.document_parser import DocumentParser
from app.agents.orchestrator import orchestrator
from app.services.proposal_generator import proposal_service
from app.services.export_service import export_service
from app.worker.celery_app import celery_app


def _safe_generate_pdf(docx_path: str) -> str | None:
    """Converts the DOCX file to PDF safely on Windows without using GTK/GLib/WeasyPrint."""
    try:
        from docx2pdf import convert
        # Derive output PDF filename from the DOCX path
        pdf_path = os.path.splitext(docx_path)[0] + ".pdf"
        convert(docx_path, pdf_path)
        if os.path.exists(pdf_path):
            return pdf_path
    except Exception as err:
        print(f"[Export Warning] Could not convert DOCX to PDF automatically: {err}")
    return None


async def _process_rfp_pipeline(rfp_id: int):
    async with AsyncSessionLocal() as db:
        # 1. Fetch RFP
        rfp = await db.get(RFP, rfp_id)
        if not rfp:
            return

        try:
            # 2. Parsing phase
            rfp.status = RFPStatus.PARSING
            await db.commit()

            sections = DocumentParser.parse_file(rfp.file_path, rfp.file_type)
            full_text = "\n\n".join([f"## {s.title}\n{s.content}" for s in sections])

            # 3. Extraction phase (Sequential)
            rfp.status = RFPStatus.REQUIREMENTS_EXTRACTED
            await db.commit()

            extraction_output = await orchestrator.run_extraction_pipeline(full_text)

            # 4. Specialist Analysis phase
            rfp.status = RFPStatus.AGENT_ANALYSIS_IN_PROGRESS
            await db.commit()

            analyses = await orchestrator.run_parallel_analysis(
                db=db, requirements=extraction_output.requirements
            )

            rfp.status = RFPStatus.AGENT_ANALYSIS_COMPLETED
            await db.commit()

            # 5. Proposal Generation & Artifact Export
            proposal_draft = await proposal_service.compile_proposal(
                db=db,
                rfp_id=rfp.id,
                client_name=extraction_output.client_name or rfp.client_name or "Unknown Client",
                rfp_title=extraction_output.rfp_title,
                requirements=extraction_output.requirements,
                analyses=analyses,
            )

            prefix = f"proposal_rfp_{rfp.id}_v{proposal_draft.version}"
            docx_path = export_service.generate_docx(proposal_draft.markdown_content, prefix)

            # Safe PDF generation avoiding GLib assertion crashes
            pdf_path = _safe_generate_pdf(docx_path)

            proposal_draft.docx_artifact_path = docx_path
            proposal_draft.pdf_artifact_path = pdf_path

            rfp.status = RFPStatus.PENDING_HUMAN_APPROVAL
            await db.commit()

        except Exception as e:
            rfp.status = RFPStatus.FAILED
            rfp.metadata_info = {"error": str(e)}
            await db.commit()
            raise e


@celery_app.task(name="app.worker.tasks.process_rfp")
def process_rfp(rfp_id: int):
    """Sync wrapper for Celery to execute the async pipeline."""
    asyncio.run(_process_rfp_pipeline(rfp_id))
    return {"rfp_id": rfp_id, "status": "Pipeline execution initiated"}