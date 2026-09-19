import os
import shutil
import asyncio
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.rfp import RFP
from app.models.enums import RFPStatus
from app.core.config import settings
from app.worker.tasks import process_rfp

router = APIRouter()

@router.post("/upload")
async def upload_rfp(
    file: UploadFile = File(...),
    client_name: str = Form(...),
    db: AsyncSession = Depends(get_db)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename missing")
        
    ext = file.filename.split(".")[-1].lower()
    if ext not in ["pdf", "docx"]:
        raise HTTPException(status_code=400, detail="Only PDF and DOCX supported")

    # Save file to disk safely
    file_path = os.path.join(settings.UPLOAD_DIR, f"{file.filename}")
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Create DB record
    new_rfp = RFP(
        title=file.filename,
        client_name=client_name,
        file_path=file_path,
        file_type=ext,
        status=RFPStatus.UPLOADED,
    )
    db.add(new_rfp)
    await db.commit()
    await db.refresh(new_rfp)

    # Trigger Celery background pipeline
    process_rfp.delay(new_rfp.id)

    return {"id": new_rfp.id, "uuid": new_rfp.uuid, "status": new_rfp.status.value, "message": "Pipeline started"}

@router.get("/{rfp_id}")
async def get_rfp_status(rfp_id: int, db: AsyncSession = Depends(get_db)):
    rfp = await db.get(RFP, rfp_id)
    if not rfp:
        raise HTTPException(status_code=404, detail="RFP not found")
    return {"id": rfp.id, "status": rfp.status.value}

@router.get("/{rfp_id}/stream")
async def stream_rfp_status(rfp_id: int, db: AsyncSession = Depends(get_db)):
    """Server-Sent Events (SSE) stream for real-time frontend status updates."""
    async def event_generator():
        last_status = None
        while True:
            rfp = await db.get(RFP, rfp_id)
            if not rfp:
                yield f"data: {{\"error\": \"RFP not found\"}}\n\n"
                break
                
            current_status = rfp.status.value
            if current_status != last_status:
                yield f"data: {{\"status\": \"{current_status}\"}}\n\n"
                last_status = current_status
                
            if rfp.status in [RFPStatus.PENDING_HUMAN_APPROVAL, RFPStatus.APPROVED, RFPStatus.FAILED, RFPStatus.REJECTED]:
                break
                
            await asyncio.sleep(2)  # Polling interval
            await db.refresh(rfp)
            
    return StreamingResponse(event_generator(), media_type="text/event-stream")