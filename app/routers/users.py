from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID
from app.schemas import UserCreate, UserUpdate, UserResponse
from app.services import UserService
from app.dependencies import get_user_service

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", response_model=UserResponse)
def create_user(
    user: UserCreate,
    service: UserService = Depends(get_user_service)
):
    return service.create(user.name, user.email)


@router.get("", response_model=list[UserResponse])
def list_users(
    service: UserService = Depends(get_user_service)
):
    return service.get_all()


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(
    user_id: UUID,
    service: UserService = Depends(get_user_service)
):
    user = service.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: UUID,
    user: UserUpdate,
    service: UserService = Depends(get_user_service)
):
    updated = service.update(user_id, user.name, user.email)
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated


@router.delete("/{user_id}")
def delete_user(
    user_id: UUID,
    service: UserService = Depends(get_user_service)
):
    success = service.delete(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted logically"}
