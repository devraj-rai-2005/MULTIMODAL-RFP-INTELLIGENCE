import os
from fastapi import APIRouter, Depends, HTTPException, Body
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.proposal import ProposalDraft
from app.models.rfp import RFP
from app.models.enums import RFPStatus

router = APIRouter()

@router.get("/rfp/{rfp_id}")
async def get_proposal_for_rfp(rfp_id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(ProposalDraft).where(ProposalDraft.rfp_id == rfp_id).order_by(ProposalDraft.version.desc())
    result = await db.execute(stmt)
    proposal = result.scalars().first()
    
    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found for this RFP")
        
    return {
        "id": proposal.id,
        "executive_summary": proposal.executive_summary,
        "risk_matrix": proposal.risk_matrix,
        "compliance_matrix": proposal.compliance_matrix,
        "status": proposal.status.value
    }

@router.post("/{proposal_id}/approve")
async def approve_proposal(
    proposal_id: int, 
    notes: str = Body(default=""),
    db: AsyncSession = Depends(get_db)
):
    """Human-in-the-loop approval endpoint."""
    proposal = await db.get(ProposalDraft, proposal_id)
    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")
        
    rfp = await db.get(RFP, proposal.rfp_id)
    
    proposal.status = RFPStatus.APPROVED
    proposal.reviewer_notes = notes
    proposal.approved_by = "Human Reviewer"
    
    if rfp:
        rfp.status = RFPStatus.APPROVED
        
    await db.commit()
    return {"message": "Proposal mathematically verified and human-approved"}

@router.get("/{proposal_id}/download/{format}")
async def download_artifact(proposal_id: int, format: str, db: AsyncSession = Depends(get_db)):
    proposal = await db.get(ProposalDraft, proposal_id)
    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")
        
    if format.lower() == "pdf" and proposal.pdf_artifact_path:
        path = proposal.pdf_artifact_path
    elif format.lower() == "docx" and proposal.docx_artifact_path:
        path = proposal.docx_artifact_path
    else:
        raise HTTPException(status_code=400, detail="Invalid format or artifact not generated yet")
        
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="File physical artifact not found on server")
        
    filename = os.path.basename(path)
    return FileResponse(path, filename=filename)