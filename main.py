from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from typing import List

app = FastAPI()

# In-memory storage
resumes = []

# Resume Schema
class Resume(BaseModel):
    name: str
    email: EmailStr
    phone: str
    skills: List[str]

# Health Check Endpoint
@app.get("/health", status_code=200)
def health_check():
    return {"status": "healthy"}

# Create Resume
@app.post("/resumes", status_code=201)
def create_resume(resume: Resume):
    resumes.append(resume)
    return {"message": "Resume added successfully", "data": resume}

# Get All Resumes
@app.get("/resumes", status_code=200)
def get_resumes():
    return resumes
