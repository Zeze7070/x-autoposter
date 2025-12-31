from fastapi import FastAPI
from backend.app.auth import router as auth_router
from backend.app.routes import router as api_router
from backend.app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router, prefix="/auth")
app.include_router(api_router)
