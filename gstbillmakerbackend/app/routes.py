from fastapi import APIRouter, HTTPException
from .database import db
from .models import RegisterUser, LoginUser
from passlib.hash import bcrypt

router = APIRouter()

# Register user
@router.post("/register")
def register(user: RegisterUser):
    existing_user = db.users.find_one({"username": user.username})
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")

    existing_email = db.users.find_one({"gmail": user.gmail})
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already exists")

    hashed_password = bcrypt.hash(user.password)
    db.users.insert_one({
        "username": user.username,
        "password": hashed_password,
        "gmail": user.gmail,
        "phone": user.phone,
        "gender": user.gender
    })
    return {"message": "User registered successfully"}


# Login
@router.post("/login")
def login(user: LoginUser):
    db_user = db.users.find_one({"username": user.username})
    if not db_user or not bcrypt.verify(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"message": "Login successful"}
