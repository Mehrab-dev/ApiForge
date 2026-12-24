
from fastapi import APIRouter, status, HTTPException, Depends

from uuid import UUID

from app.modules.users.application.services import UserService
from app.modules.users.application.dtos import UserSignupDTO, UserUpdateEmailDTO, UserUpdatePasswordDTO
from app.modules.users.presentation.schemas import (
    UserSignupSchema,
    UserUpdateEmailSchema,
    UserUpdatePasswordSchema,
    UserResponseSchema
)

from app.modules.users.presentation.dependencies import get_user_service



router = APIRouter(tags=["users"])


@router.post("/signup", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
async def signup(
    *,
    payload: UserSignupSchema,
    service: UserService = Depends(get_user_service)
):
    dto_payload = UserSignupDTO(email=payload.email, password=payload.password)
    return await service.signup(payload=dto_payload)



@router.get("/info", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
async def get_info(
    *,
    user_id: UUID,
    service: UserService = Depends(get_user_service)
):
    return await service.get_info(user_id=user_id)



@router.patch("/update-email", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
async def update_email(
    *,
    user_id: UUID,
    payload: UserUpdateEmailSchema,
    service: UserService = Depends(get_user_service)
):
    dto_payload = UserUpdateEmailDTO(new_email=payload.new_email)
    return await service.update_email(user_id=user_id, payload=dto_payload)



@router.patch("/update-password", response_model=UserResponseSchema, status_code=status.HTTP_200_OK)
async def update_password(
    *,
    user_id: UUID,
    payload: UserUpdatePasswordSchema,
    service: UserService = Depends(get_user_service)
):
    dto_payload = UserUpdatePasswordDTO(new_password=payload.new_password)
    return await service.update_password(user_id=user_id, payload=dto_payload)



@router.delete("/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete(
    *,
    user_id: UUID,
    service: UserService = Depends(get_user_service)
):
    await service.delete(user_id=user_id)