from fastapi import APIRouter, Depends
from app.core.security import require_user

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me")
async def me(user: dict = Depends(require_user)):
    return {"success": True, "data": user}

@router.get("/me/progress")
async def progress(user: dict = Depends(require_user)):
    # Firestore persistence is intentionally a separate next step; never trust a client-supplied UID.
    return {"success": True, "data": [], "user_id": user["uid"]}
