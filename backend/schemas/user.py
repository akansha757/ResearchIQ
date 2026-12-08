
from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
import re


# PASSWORD VALIDATION
def validate_strong_password(password: str) -> str:
    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters")

    if len(password) > 64:
        raise ValueError("Password cannot exceed 64 characters")

    if not re.search(r"[A-Z]", password):
        raise ValueError("Password must contain an uppercase letter")

    if not re.search(r"[a-z]", password):
        raise ValueError("Password must contain a lowercase letter")

    if not re.search(r"[0-9]", password):
        raise ValueError("Password must contain a number")

    if not re.search(r"[^A-Za-z0-9]", password):
        raise ValueError("Password must contain a special character")

    return password


# SIGNUP - REQUEST OTP
class SignupStart(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=5, max_length=255)


# VERIFY EMAIL OTP
class OTPVerify(BaseModel):
    email: str
    otp: str = Field(pattern=r"^[0-9]{6}$")


# SET PASSWORD AFTER OTP VERIFICATION
class SetPassword(BaseModel):
    email: str
    password: str = Field(min_length=8, max_length=64)

    @field_validator("password")
    @classmethod
    def check_password(cls, value):
        return validate_strong_password(value)


# REGISTER
class UserCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: str
    password: str = Field(min_length=8, max_length=64)

    @field_validator("password")
    @classmethod
    def check_password(cls, value):
        return validate_strong_password(value)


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
    new_password: str = Field(min_length=8, max_length=64)

    @field_validator("new_password")
    @classmethod
    def check_password(cls, value):
        return validate_strong_password(value)
