from fastapi import FastAPI

from settings.settings import load_settings


async def lifespan(app: FastAPI):
    app.state.settings = load_settings()
    yield