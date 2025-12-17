from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

import uvicorn

from app.api.routes import router
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_TITLE, version=settings.VERSION)

app.mount("/static", StaticFiles(directory=settings.STATIC_DIR), name="static")

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)