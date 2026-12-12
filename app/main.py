import os
import logging
import sqlite3
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.models import Idea, IdeaRequest
from app.store import IdeaStore

logger = logging.getLogger(__name__)

def create_app(db_path: str = None) -> FastAPI:
    app = FastAPI(title="Campus Idea Board")
    store = IdeaStore(db_path=db_path)
    allowed_origin = os.environ.get("ALLOWED_ORIGIN", "http://localhost:5173")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[allowed_origin],
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request: Request, error: RequestValidationError):
        return JSONResponse(status_code=400, content={"message": "Invalid request"})

    @app.exception_handler(sqlite3.Error)
    async def database_error(request: Request, error: sqlite3.Error):
        logger.error("Database operation failed", exc_info=error)
        return JSONResponse(status_code=500, content={"message": "Database error"})

    @app.get("/api/hello")
    def hello():
        return {"message": "Hello from the Campus Idea Board! - Joseph"}

    @app.get("/api/ideas")
    def get_ideas() -> list[Idea]:
        return store.find_all()

    @app.post("/api/ideas", status_code=201)
    def create_idea(request: IdeaRequest) -> Idea:
        return store.add(request)

    return app

app = create_app()
