
from fastapi import APIRouter, Depends

from app.modules.auth.presentation.schemas import AuthLoginSchema
from app.modules.auth.application.services import AuthService
from app.modules.auth.application.dtos import AuthLoginDTO

from app.modules.auth.presentation.dependencies import get_auth_service


router = APIRouter()


@router.post("/login")
async def login(
    *, 
    payload: AuthLoginSchema,
    service: AuthService = Depends(get_auth_service)
):
    dto_payload = AuthLoginDTO(email=payload.email, password=payload.password)
    return await service.login(payload=dto_payload)