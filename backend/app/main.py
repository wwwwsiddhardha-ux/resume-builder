# D:\work\Deals project\resume-builder\backend\app\main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.routers import auth, users, resumes, tasks, progress, scheduler, recommendations
from app.core.config import settings

# Define the core application instance outside the function so it can be used globally (e.g., by uvicorn)
app = FastAPI(title="Professional Resume Builder")

def initialize_app(app: FastAPI):
    """Initializes middleware and routers."""
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
    app.include_router(resumes.router, prefix="/api/v1/resumes", tags=["resumes"])
    app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])
    app.include_router(progress.router, prefix="/api/v1/progress", tags=["progress"])
    app.include_router(scheduler.router, prefix="/api/v1/scheduler", tags=["scheduler"])
    app.include_router(recommendations.router, prefix="/api/v1/recommendations", tags=["recommendations"])

# FIX: Define the create_app function that Alembic is looking for
def create_app() -> FastAPI:
    """Function required by Alembic's env.py to load the application context."""
    global app
    initialize_app(app)
    return app

# Initialize the application for global use (e.g., uvicorn)
initialize_app(app)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Professional Resume Builder API"}