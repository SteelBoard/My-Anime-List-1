from fastapi import APIRouter, HTTPException
from src.schemas import UserSchemaUpdate, UserSchemaCreate, UserSchemaResponce
from typing import List, Optional
from src.services import UsersCRUD


routers_user = APIRouter(
    prefix="/users",
    tags=["Users"],
)

@routers_user.post(
    "/",
    summary="add new user",
    response_model=UserSchemaResponce
)
def create_user(user_data: UserSchemaCreate) -> UserSchemaResponce:
    new_user = UsersCRUD.create_user(user_data)
    return new_user
    