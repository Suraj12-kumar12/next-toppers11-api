from fastapi import Header, HTTPException
from app.config import settings

_firebase_app = None

def _firebase():
    global _firebase_app
    if _firebase_app:
        return _firebase_app
    if not settings.firebase_project_id:
        raise HTTPException(status_code=503, detail="Firebase authentication is not configured")
    try:
        import firebase_admin
        from firebase_admin import credentials
        import json
        if settings.firebase_service_account_json:
            cred = credentials.Certificate(json.loads(settings.firebase_service_account_json))
        else:
            cred = credentials.ApplicationDefault()
        _firebase_app = firebase_admin.initialize_app(cred, {"projectId": settings.firebase_project_id})
        return _firebase_app
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Firebase initialization failed: {type(exc).__name__}")

async def require_user(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Bearer token required")
    token = authorization.removeprefix("Bearer ").strip()
    try:
        from firebase_admin import auth
        decoded = auth.verify_id_token(token, app=_firebase())
        return {"uid": decoded["uid"], "email": decoded.get("email")}
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired Firebase ID token")
