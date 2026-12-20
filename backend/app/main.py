from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.v1 import courses, subjects, users, admin

app = FastAPI(title=settings.app_name, version="0.1.0", description="Authorized course catalog integration API")
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in __import__('os').getenv('CORS_ORIGINS', 'http://localhost:5173').split(',')], allow_credentials=True, allow_methods=["GET", "POST", "PUT", "DELETE"], allow_headers=["Authorization", "Content-Type"])
app.include_router(courses.router, prefix=settings.api_prefix)
app.include_router(subjects.router, prefix=settings.api_prefix)
app.include_router(users.router, prefix=settings.api_prefix)
app.include_router(admin.router, prefix=settings.api_prefix)

@app.get("/health")
async def health():
    return {"status": "ok", "environment": settings.environment}
