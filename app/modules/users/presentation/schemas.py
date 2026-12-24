
from pydantic import BaseModel, Field, EmailStr, model_validator
from uuid import UUID
from datetime import datetime


class UserSignupSchema(BaseModel):
    email: EmailStr = Field(..., max_length=255, description="Email of the user for signup")
    password: str = Field(..., max_length=255, description="Password of the user for signup")
    confirm_password: str = Field(..., max_length=255, description="Confirm password of the user for signup")

    @model_validator(mode="after")
    def chack_match_password(self):
        if self.password != self.confirm_password:
            raise ValueError("Password do not match.")
        return self



class UserUpdateEmailSchema(BaseModel):
    new_email: EmailStr = Field(..., max_length=255, description="New email of the user for update")



class UserUpdatePasswordSchema(BaseModel):
    new_password: str = Field(..., max_length=255, description="New password of the user for update password")
    confirm_new_password: str = Field(..., max_length=255, description="Confirm new password of the user for update password")

    @model_validator(mode="after")
    def check_match_password(self):
        if self.new_password != self.confirm_new_password:
            raise ValueError("Password do not match.")
        return self



class UserResponseSchema(BaseModel):
    id: UUID
    email: EmailStr
    is_active: bool
    created_at: datetime
    updated_at: datetime