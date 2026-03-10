from fastapi import APIRouter

from coffee_shop.users.schemas import UserCreate, UserSchema, UserUpdate

router = APIRouter(prefix="/users")


@router.post("")
async def register(user: UserCreate) -> UserSchema: ...


@router.get("/me")
async def get_me() -> UserSchema: ...


@router.put("/me")
async def update_me(user: UserUpdate) -> UserSchema: ...
