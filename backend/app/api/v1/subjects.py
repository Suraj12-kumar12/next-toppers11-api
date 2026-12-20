from fastapi import APIRouter, HTTPException
from app.dependencies import get_provider

router = APIRouter(prefix="/courses", tags=["subjects"])

@router.get("/{course_id}/subjects")
async def list_subjects(course_id: str):
    try:
        data = await get_provider().list_subjects(course_id)
    except NotImplementedError:
        raise HTTPException(status_code=501, detail="Official integration is not implemented yet")
    return {"success": True, "data": data}
