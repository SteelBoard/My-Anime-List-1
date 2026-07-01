from pydantic import Field, ConfigDict, BaseModel
from typing import Optional
from datetime import datetime
from src.enums import RoleUsers


class UserSchemaCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid"
    )
    
    login: str = Field(min_length=3, max_length=50, description="User login")
    password: str = Field(min_length=6, max_length=30, description="User password")
    
    
class UserSchemaUpdate(BaseModel):
    model_config = ConfigDict(
        extra="forbid"
    )
        
    login: Optional[str] = Field(min_length=3, max_length=50, description="User login")
    password: Optional[str] = Field(min_length=6, max_length=30, description="User password")
    
    
class UserAdminSchemaUpdate(UserSchemaUpdate):
    is_block: Optional[bool] = None
    role: Optional["RoleUsers"] = None
    
class UserSchemaResponce(BaseModel):
    id: int
    login: str
    role: RoleUsers
    is_block: bool
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
    

    