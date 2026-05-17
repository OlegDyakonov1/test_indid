from pydantic import BaseModel
from typing import Optional

class UserRole(BaseModel):
    id: int
    name: str
    description: str

class UserProfileData(BaseModel):
    """Данные профиля из ответа /api/profiles/me"""
    id: int
    username: str
    email: str
    role_id: int
    profile_id: Optional[int] = None
    is_active: bool
    created_at: str
    updated_at: str
    role: UserRole

class GetProfileResponse(BaseModel):
    """Ответ при получении профиля"""
    message: str
    profile: UserProfileData

class UpdateProfileRequest(BaseModel):
    """Запрос на обновление профиля"""
    name: Optional[str] = None
    surname: Optional[str] = None
    middlename: Optional[str] = None
    birthdate: Optional[str] = None
    about: Optional[str] = None
    links: Optional[str] = None

class UpdateProfileResponse(BaseModel):
    """Ответ при обновлении профиля"""
    message: str
    profile: UserProfileData

class CreateProfileRequest(BaseModel):
    """Запрос на создание профиля"""
    name: str
    surname: str
    middlename: Optional[str] = None
    birthdate: Optional[str] = None
    about: Optional[str] = None
    links: Optional[str] = None

class CreateProfileResponse(BaseModel):
    """Ответ при создании профиля"""
    message: str
    profile: UserProfileData