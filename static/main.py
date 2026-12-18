from fastapi import FastAPI , HTTPException
from pydantic import BaseModel, Field


app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hi it is working"}

class TaskCreate(BaseModel):
    title:str = Field(min_length=1)

tasks = []

@app.post("/tasks", status_code=201)
def create_task(data:TaskCreate):
    task = {
        "id": len(tasks) + 1,
        "title": data.title
    }

    tasks.append(task)
    return task

@app.get("/tasks")
def get_tasks():
    return tasks
