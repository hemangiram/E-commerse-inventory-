from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.schemas.user import (
    UserCreate,
    UserLogin,
    UserResponse
)

from app.services.auth_service import (
    register_user,
    login_user,
    get_current_user,
)

from app.models.user import User
from fastapi.security import OAuth2PasswordRequestForm



router =  APIRouter(
    prefix="/api/auth",
    tags=["Authentication"],
)



@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    )
def register(
    user_data:UserCreate,
    db:Session = Depends(get_db),
):
    """
    Register a new user
    """

    return register_user(
        db=db,
        user_data=user_data,
    )



@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):

    login_data = UserLogin(
        email=form_data.username,
        password=form_data.password
    )
    return login_user(
        db=db,
        login_data=login_data,
    )




@router.get(
    "/me",
    response_model=UserResponse,
)
def read_current_user(
    current_user: User = Depends(get_current_user)
):
    """
    Return Currently authenticated user
    """

    return current_user



