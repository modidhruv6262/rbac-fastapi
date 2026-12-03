from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from app.models.user import ROle

class UserCreate(BaseModel):
    email:EmailStr
    full_name:str = Field(min_length = 2, max_length = 100)
    password: str = Field(min_length = 6, max_length = 20)

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: ROle
    is_active: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes = True)    model_config = ConfigDict(from_attributes = True)


class UserUpdate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)


class UserStatusUpdate(BaseModel):
    is_active: bool


class UserRoleUpdate(BaseModel):
    role: ROle



