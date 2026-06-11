from fastapi import FastAPI
from pydantic import BaseModel
import json

class Finding(BaseModel):
    id: int
    title: str
    description: str
    severity: str

app= FastAPI()
@app.get("/")
def root():
    return {"message": "Welcome to Phantom Strike API"}

@app.get("/findings")
def get_findings():
    with open("data/victim.json", "r") as f:
        data = json.load(f)
    return data

@app.post("/findings/add")
def add_finding(finding: Finding):
    with open("data/victim.json", "r") as f:
        data = json.load(f)
    data.append(finding.dict())
    with open("data/victim.json", "w") as f:
        json.dump(data, f, indent=4)
    return {"message": "Finding added successfully"}

@app.get("/victim")
def get_victim():
    with open("data/victim.json", "r") as f:
        data = json.load(f)
    return data

@app.post("/victim/add")
def add_victim(victim: dict):
    with open("data/victim.json", "r") as f:
        data = json.load(f)
    data.append(victim)
    with open("data/victim.json", "w") as f:
        json.dump(data, f, indent=4)
    return {"message": "Victim added successfully"}

@app.get("/phases")
def get_phases():
    with open("data/victim.json", "r") as f:
        data = json.load(f)
    return data
