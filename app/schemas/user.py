from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# 🔹 RESPONSE MODEL
class UserResponse(BaseModel):
    id: int
    email: EmailStr

    class Config:
        from_attributes = True