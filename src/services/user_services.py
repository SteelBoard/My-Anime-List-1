from datetime import datetime
from sqlalchemy import select, func
from src.core import sync_session_factory
from src.models import User
from src.schemas import UserSchemaCreate, UserSchemaResponce, UserSchemaUpdate
from pwdlib import PasswordHash


class UsersCRUD:
    
    @staticmethod
    def hash_password(password: str) -> str:
        password_context = PasswordHash.recommended()
        return password_context.hash(password)
        
    
    @staticmethod
    def create_user(user_data: UserSchemaCreate) -> User:
        with sync_session_factory() as session:
            
            hashed_password = UsersCRUD.hash_password(user_data.password)
            
            new_user = User(
                login = user_data.login,
                password_hash = hashed_password,
            )
            
            session.add(new_user)
            session.commit()
            session.refresh(new_user)

            return new_user