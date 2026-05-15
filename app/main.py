import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import SessionLocal
from app.routes.auth_routes import router as auth_router
from app.core.exceptions import BadRequestException, UnauthorizedException, NotFoundException
from app.core.error_handlers import bad_request_handler, unauthorized_handler, not_found_handler
from app.repositories.rol_repository import RolRepository


@asynccontextmanager
async def lifespan(app: FastAPI):
    db = SessionLocal()
    try:
        RolRepository(db).seed_default_roles()
    finally:
        db.close()
    yield


origins = os.getenv("CORS_ORIGINS", "*").split(",")

app = FastAPI(title="Auth API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(BadRequestException, bad_request_handler)
app.add_exception_handler(UnauthorizedException, unauthorized_handler)
app.add_exception_handler(NotFoundException, not_found_handler)

app.include_router(auth_router)
