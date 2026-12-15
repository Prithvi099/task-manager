from fastapi import FastAPI
from backend.config import settings
from backend.database import init_db , get_session , engine
from backend.models import Task

def lifespan(app:FastAPI):
    def init_db():
        try:
            yield
        finally:
            engine.dispose() 
    
app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION, debug=settings.DEBUG, lifespan=lifespan)


@app.get('/health')
def health():
    return {'status': 'ok'}
