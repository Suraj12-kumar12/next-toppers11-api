from fastapi import APIRouter, HTTPException
from app.dependencies import get_provider

router = APIRouter(prefix="/courses", tags=["courses"])

@router.get("")
async def list_courses():
    try:
        return {"success": True, "data": await get_provider().list_courses()}
    except NotImplementedError:
        raise HTTPException(status_code=501, detail="Official integration is not implemented yet")

@router.get("/{course_id}")
async def get_course(course_id: str):
    try:
        item = await get_provider().get_course(course_id)
    except NotImplementedError:
        raise HTTPException(status_code=501, detail="Official integration is not implemented yet")
    if not item:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"success": True, "data": item}
