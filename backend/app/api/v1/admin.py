from fastapi import APIRouter, Depends
from app.core.security import require_user
from app.core.permissions import require_admin

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/health")
async def admin_health(user: dict = Depends(require_user)):
    require_admin(user)
    return {"success": True, "message": "Admin authorization passed"}
