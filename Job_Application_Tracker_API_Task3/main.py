from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import json
import os

app = FastAPI()

APPLICATIONS_FILE = "applications.json"

# Create file if it doesn't exist
def load_applications():
    if not os.path.exists(APPLICATIONS_FILE):
        with open(APPLICATIONS_FILE, "w") as f:
            json.dump([], f)
    with open(APPLICATIONS_FILE, "r") as f:
        return json.load(f)

def save_applications(data):
    with open(APPLICATIONS_FILE, "w") as f:
        json.dump(data, f, indent=4)

class JobApplication(BaseModel):
    name: str
    company: str
    position: str
    status: str  # pending, accepted, rejected

@app.get("/")
def hello():
    return {"message": "Job Tracker API is running!"}

@app.post("/applications/")
def create_application(application: JobApplication):
    try:
        apps = load_applications()
        apps.append(application.dict())
        save_applications(apps)
        return {"message": "Application added", "data": application}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/applications/")
def get_all():
    try:
        return load_applications()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/applications/search")
def search_applications(status: str):
    try:
        apps = load_applications()
        results = [app for app in apps if app["status"].lower() == status.lower()]
        if not results:
            raise HTTPException(status_code=404, detail="No applications with that status")
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
