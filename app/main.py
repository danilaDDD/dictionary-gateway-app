from fastapi import FastAPI

from app.lifespan import lifespan
from app.middlewares.logging_middleware import LoggingMiddleware
from app.routers.users.auth_router import auth_router
from app.routers.users.user_router import user_router
from app.logging import initialize_logger
app = FastAPI(lifespan=lifespan)
app.include_router(user_router)
app.include_router(auth_router)

app.add_middleware(LoggingMiddleware)

initialize_logger(app)

