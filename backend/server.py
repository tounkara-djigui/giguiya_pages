import os
from contextlib import asynccontextmanager
from urllib.parse import urlparse

from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import client, init_indexes
from app.routers import admin, auth, events, files, inquiries, members, projects
from app.seed import seed
from app.services.storage_service import init_storage

def _origin(url: str) -> str:
    p = urlparse(url)
    return f"{p.scheme}://{p.netloc}" if p.netloc else ""


ALLOWED_ORIGINS = [o for o in {_origin(settings.FRONTEND_URL), _origin(os.environ.get("APP_URL", "")), "http://localhost:3000"} if o]


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_indexes()
    await seed()
    init_storage()
    yield
    client.close()


app = FastAPI(title="Giguiya API", lifespan=lifespan)


@app.middleware("http")
async def origin_guard(request: Request, call_next):
    origin = request.headers.get("origin")
    if (request.method in ("POST", "PUT", "PATCH", "DELETE") and origin
            and "access_token" in request.cookies and origin not in ALLOWED_ORIGINS):
        return JSONResponse(status_code=403, content={"detail": "Origine non consentita"})
    return await call_next(request)


app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api = APIRouter(prefix="/api")


@api.get("/health")
async def health():
    return {"status": "ok"}


for module in (auth, members, events, projects, admin, files, inquiries):
    api.include_router(module.router)

app.include_router(api)
