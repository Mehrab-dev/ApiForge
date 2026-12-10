
from pydantic import BaseModel, Field, EmailStr, model_validator
from uuid import UUID
from datetime import datetime


class UserSignupSchema(BaseModel):
    email: EmailStr = Field(..., max_length=255, description="email of the user for signup")
    password: str = Field(..., description="password of the user for signup")
    confirm_password: str = Field(..., description="confirm password of the user for signup")

    @model_validator(mode="after")
    def check_match_password(self):
        if self.password != self.confirm_password:
            raise ValueError("password does not match")
        return self



class UserUpdateEmailSchema(BaseModel):
    email: EmailStr = Field(..., max_length=255, description="email of the user for update")



class UserUpdatePasswordSchema(BaseModel):
    password: str = Field(..., description="new password of the user for update password")
    confirm_password: str = Field(..., description="confirm new password of the user for update password")


    @model_validator(mode="after")
    def check_match_password(self):
        if self.password != self.confirm_password:
            raise ValueError("password does not match")
        return self



class UserResponseSchema(BaseModel):
    id: UUID
    email: EmailStr
    is_active: bool
    created_at: datetime
    updated_at: datetime