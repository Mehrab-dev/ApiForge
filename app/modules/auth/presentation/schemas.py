
from pydantic import BaseModel, EmailStr, Field


class AuthLoginSchema(BaseModel):
    email: EmailStr = Field(..., max_length=255, description="Email of the user for login")
    password: str = Field(..., description="Password of the user for login")