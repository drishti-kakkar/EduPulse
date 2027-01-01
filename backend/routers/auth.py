
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.auth import (
    LoginRequest,
    TokenResponse,
    CurrentUserResponse,
    ChangePasswordRequest
)
from schemas.user import UserCreate, UserResponse
from services import auth_service
from dependencies.auth import get_current_user
from models.user import User


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    data: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only administrators can provision accounts."
        )

    if current_user.institution_id != data.institution_id:
        raise HTTPException(
            status_code=403,
            detail="Cannot provision accounts for another institution."
        )

    result = auth_service.create_user(db, data)

    errors = {
        "invalid_institution": (404, "Institution not found."),
        "invalid_identity": (400, "Invalid academic identity."),
        "invalid_role": (400, "Invalid user role."),
        "duplicate": (409, "Email already registered.")
    }

    if isinstance(result, str) and result in errors:
        code, message = errors[result]
        raise HTTPException(status_code=code, detail=message)

    return result


@router.post("/login", response_model=TokenResponse)
def login(
    data: LoginRequest,
    db: Session = Depends(get_db)
):
    result = auth_service.authenticate_user(
        db,
        str(data.email),
        data.password
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    user, token = result

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.get("/me", response_model=CurrentUserResponse)
def get_me(
    current_user: User = Depends(get_current_user)
):
    return current_user


@router.patch("/change-password", status_code=status.HTTP_200_OK)
def change_password(
    data: ChangePasswordRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = auth_service.change_user_password(
        db=db,
        user=current_user,
        current_password=data.current_password,
        new_password=data.new_password
    )

    if result == "invalid_current_password":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect."
        )

    if result == "same_password":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password must be different from current password."
        )

    return {"message": "Password changed successfully."}
