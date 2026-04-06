from fastapi import FastAPI
from app.database import engine
from app.models import User, FinancialRecord
from app.database import Base
from app.routers import auth, users, records, dashboard

# Database tables banao
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance Dashboard API",
    description="Backend API for Finance Dashboard with Role Based Access Control",
    version="1.0.0"
)

# Routers include karo
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(records.router)
app.include_router(dashboard.router)

@app.get("/")
def root():
    return {
        "message": "Finance Dashboard API is running",
        "docs": "/docs",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "ok"}

