from contextlib import asynccontextmanager
from fastapi import FastAPI
from backend.config import settings
from backend.database import init_db , get_session , engine
from backend.models import Task
@asynccontextmanager
async def lifespan(app:FastAPI):
    await init_db()
    try:
        yield
    finally:
        await engine.dispose()

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION, debug=settings.DEBUG, lifespan=lifespan)


@app.get('/health')
async def health():
    return {'status': 'ok'}
