from app.api.routes import auth
from app.api.routes import admin, auth, superadmin, users
from fastapi import FastAPI
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine
from app.models import user

Base.metadata.create_all(bind = engine)

app = FastAPI(title = settings.APP_NAME)

app.include_router(auth.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(admin.router, prefix="/api/v1")
app.include_router(superadmin.router, prefix="/api/v1")

@app.get("/check")
def check():
    return {"status": "good"}