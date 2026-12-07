
from fastapi import FastAPI

from routes.auth import router as auth_router
from routes.research import router as research_router

app = FastAPI(
    title="ResearchIQ API",
    description="AI Research Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to ResearchIQ!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(auth_router)
app.include_router(research_router)
