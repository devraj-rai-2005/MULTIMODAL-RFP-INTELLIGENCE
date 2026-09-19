from fastapi import APIRouter
from app.api.endpoints import rfps, proposals

api_router = APIRouter()

api_router.include_router(rfps.router, prefix="/rfps", tags=["RFP Ingestion"])
api_router.include_router(proposals.router, prefix="/proposals", tags=["Proposal Output & HITL"])