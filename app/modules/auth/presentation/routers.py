
from fastapi import APIRouter, Depends

from app.modules.auth.presentation.schemas import AuthLoginSchema, AuthLogoutSchema, AuthRefreshTokenSchema
from app.modules.auth.application.services import AuthService
from app.modules.auth.application.dtos import AuthLoginDTO

from app.modules.auth.presentation.dependencies import get_auth_service


router = APIRouter(tags=["auth"])


@router.post("/login")
async def login(
    *, 
    payload: AuthLoginSchema,
    service: AuthService = Depends(get_auth_service)
):
    dto_payload = AuthLoginDTO(email=payload.email, password=payload.password)
    return await service.login(payload=dto_payload)


@router.post("/logout")
async def logout(
    *,
    payload: AuthLogoutSchema,
    service: AuthService = Depends(get_auth_service)
):
    await service.logout(token=payload.refresh_token)
    return {"message": "Successfully logout."}



@router.post("/refresh-token")
async def refresh_token(
    *,
    payload: AuthRefreshTokenSchema,
    service: AuthService = Depends(get_auth_service)
):
    return await service.refresh_token(token=payload.refresh_token)