# Import FastAPI - this is the framework that handles all the web server stuff
from fastapi import FastAPI

# Import BaseModel from Pydantic - this lets us define what our data should look like
from pydantic import BaseModel


# Create the FastAPI app - this is the object uvicorn looks for when you run "uvicorn main:app"
app = FastAPI()


# --- Temporary in-memory storage ---
# A plain Python list that holds all goals while the server is running
# This resets every time you restart the server (PostgreSQL will replace this later)
goals = []

# A counter so each goal gets a unique ID (1, 2, 3, ...)
next_id = 1


# --- Data model ---
# This defines the "shape" of a goal - what fields it must have and what type they are
# Pydantic will automatically reject any request that doesn't match this shape
class Goal(BaseModel):
    title: str          # must be text
    description: str    # must be text


# --- Endpoints ---

# Root endpoint - just confirms the server is alive
# @app.get("/") means: when someone makes a GET request to "/", run this function
@app.get("/")
def root():
    return {"message": "Student Growth Platform is running!"}


# POST /goals - creates a new goal
# @app.post means this handles POST requests (sending data TO the server)
# "goal: Goal" tells FastAPI to read the incoming JSON and validate it against our Goal model
@app.post("/goals")
def create_goal(goal: Goal):
    global next_id  # we need to modify next_id which lives outside this function

    # Build a dictionary with the new goal's data
    new_goal = {
        "id": next_id,              # assign the current counter value as the ID
        "title": goal.title,        # pull title from the validated incoming data
        "description": goal.description  # pull description from the validated incoming data
    }

    goals.append(new_goal)  # add the new goal to our list
    next_id += 1            # increment the counter so the next goal gets a different ID

    return new_goal  # send the created goal back as confirmation


# GET /goals - returns all goals
# @app.get means this handles GET requests (retrieving data FROM the server)
@app.get("/goals")
def get_goals():
    return goals  # FastAPI automatically converts this Python list to a JSON array
