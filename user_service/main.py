
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from itertools import count

app = FastAPI(title="User Service")

# Temporary in-memory storage
users = {}
user_id_counter = count(1)


class User(BaseModel):
    name: str
    email: str


@app.get("/")
def home():
    return {"message": "Welcome to User Service"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# Register a user
@app.post("/users")
def create_user(user: User):
    for existing_user in users.values():
        if existing_user["email"] == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")

    user_id = next(user_id_counter)

    users[user_id] = {
        "id": user_id,
        **user.model_dump()
    }

    return users[user_id]


# Get all users
@app.get("/users")
def get_users():
    return list(users.values())


# Get a user by ID
@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    return users[user_id]


# Update a user
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    for existing_id, existing_user in users.items():
        if existing_id != user_id and existing_user["email"] == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")

    users[user_id] = {
        "id": user_id,
        **user.model_dump()
    }

    return users[user_id]


# Delete a user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    del users[user_id]

    return {"message": "User deleted successfully"}
