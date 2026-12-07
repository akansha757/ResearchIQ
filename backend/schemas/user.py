
from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


# REGISTER
class UserCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: str
    password: str = Field(min_length=8)


# USER RESPONSE
class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# LOGIN
class UserLogin(BaseModel):
    email: str
    password: str


# TOKEN RESPONSE
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# UPDATE PROFILE
class UserUpdate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)


# CHANGE PASSWORD
class PasswordChange(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8)

