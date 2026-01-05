# app/main.py
# Application entry point

from fastapi import FastAPI
from auth import router, limiter
from database import engine
from models import Base
from slowapi.middleware import SlowAPIMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Secure Auth API")

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

app.include_router(router)
