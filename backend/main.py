from fastapi import FastAPI
from backend.config import settings

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION, debug=settings.DEBUG)


@app.get('/health')
def health():
    return {'status': 'ok'}
