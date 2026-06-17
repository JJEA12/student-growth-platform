from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Temporary storage
goals = []
next_id = 1


class GoalCreate(BaseModel):
    title: str
    description: str


@app.get("/")
def home():
    return {"message": "Student Growth Platform API"}


@app.get("/goals")
def get_goals():
    return goals


@app.post("/goals")
def create_goal(goal: GoalCreate):
    global next_id

    new_goal = {
        "id": next_id,
        "title": goal.title,
        "description": goal.description,
    }

    goals.append(new_goal)
    next_id += 1

    return new_goal