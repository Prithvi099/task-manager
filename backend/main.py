from backend.routers.tasks import router
from contextlib import asynccontextmanager
from fastapi import FastAPI 
from backend.config import settings
from backend.database import init_db , engine

@asynccontextmanager
async def lifespan(app:FastAPI):
    init_db()
    try:
        yield
    finally:
        engine.dispose()

app = FastAPI(title=settings.APP_NAME, 
              version=settings.APP_VERSION, 
              debug=settings.DEBUG, 
              lifespan=lifespan)

app.include_router(router, prefix=settings.API_PREFIX)


@app.get('/health')
async def health():
    return {'status': 'ok'}


