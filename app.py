from fastapi import FastAPI
from pydantic import BaseModel
import json
import os 

class Finding(BaseModel):
    id: int
    title: str
    description: str
    severity: str

class Victim(BaseModel):
    hostname: str
    ip: str
    os: str

class PhaseUpdate(BaseModel):
    name: str
    completed: bool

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
def add_victim(victim: Victim):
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
@app.post("/phases/add")
def update_phase(phase: PhaseUpdate):

    with open("data/phases.json", "r") as f:
        phases = json.load(f)

    for p in phases:
        if p["name"] == phase.name:
            p["completed"] = phase.completed

    with open("data/phases.json", "w") as f:
        json.dump(phases, f, indent=4)

    return {
        "status": "success"
    }

@app.get("/screenshots")
def get_screenshots():

    files = os.listdir("screenshots")

    return {
        "count": len(files),
        "screenshots": files
    }
@app.get("/mitre")
def get_mitre():

    with open("data/mitre.json","r") as f:
        return json.load(f)