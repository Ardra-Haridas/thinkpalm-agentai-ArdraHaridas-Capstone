from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Sample Task Manager")

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False
    priority: Optional[str] = "medium"

tasks_db = []

@app.get("/tasks", response_model=List[Task])
async def get_tasks():
    # Simple bug: no error handling if tasks_db is empty, but returns empty list
    return tasks_db

@app.post("/tasks", response_model=Task)
async def create_task(task: Task):
    # Potential issue: no check for duplicate IDs
    tasks_db.append(task)
    return task

@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    # Inefficient search
    for task in tasks_db:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    # Bug: doesn't check if deleted
    global tasks_db
    tasks_db = [t for t in tasks_db if t.id != task_id]
    return {"message": "Deleted"}
