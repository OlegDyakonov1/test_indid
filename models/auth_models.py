from pydantic import BaseModel
from typing import Optional

class AccountInfo(BaseModel):
    """Информация об аккаунте при регистрации"""
    id: int
    username: str
    email: str

class RegisterResponse(BaseModel):
    """Ответ сервера при регистрации"""
    message: str
    account: AccountInfo

class LoginResponse(BaseModel):
    """Ответ сервера при успешном логине"""
    access_token: str
    token_type: str = "bearer"
    user: Optional[dict] = None  # Может быть или нет

class UserRole(BaseModel):
    id: int
    name: str
    description: str

class UserInfo(BaseModel):
    """Информация о пользователе при проверке токена"""
    id: int
    username: str
    email: str
    role_id: int
    profile_id: Optional[int] = None
    is_active: bool
    created_at: str
    updated_at: str
    role: UserRole

class VerifyResponse(BaseModel):
    """Ответ при проверке токена"""
    message: str
    user: UserInfo