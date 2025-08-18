from fastapi import APIRouter
from models.user import UserCreateSchema, UserLoginSchema, TokenSchema
from services import user_service

router = APIRouter(prefix="/user", tags=["User"])


@router.post("/signup", response_model=dict)
async def signup(user_data: UserCreateSchema):
    user_id = await user_service.signup_user(user_data)
    return {"message": "User created successfully", "id": user_id}


@router.post("/login", response_model=TokenSchema)
async def login(login_data: UserLoginSchema):
    return await user_service.login_user(login_data)
