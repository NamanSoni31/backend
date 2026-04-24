from fastapi import FastAPI
from app.routes import resume, jobs, recommendations
from app.database import Base, engine
from app.models import db_models

Base.metadata.create_all(bind = engine)

app = FastAPI(title = "CAIS - Resume Processor - Backend")

app.include_router(resume.router)
app.include_router(jobs.router)
app.include_router(recommendations.router)

@app.get("/")
def root():
    return {"message": "Backend is running!"}
