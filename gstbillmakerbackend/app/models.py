from pydantic import BaseModel

class RegisterUser(BaseModel):
    username: str
    password: str
    gmail: str
    phone: str
    gender: str

class LoginUser(BaseModel):
    username: str
    password: str
