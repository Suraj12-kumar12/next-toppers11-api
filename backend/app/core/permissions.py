from fastapi import HTTPException

def require_admin(user: dict):
    # Configure comma-separated Firebase UIDs in ADMIN_UIDS in production.
    import os
    allowed = {x.strip() for x in os.getenv("ADMIN_UIDS", "").split(",") if x.strip()}
    if not allowed or user["uid"] not in allowed:
        raise HTTPException(status_code=403, detail="Admin access required")
    return user
