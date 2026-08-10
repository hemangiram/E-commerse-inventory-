from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from typing import Any
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from app.models.user import User
from app.database.dependencies import get_db
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, ExpiredSignatureError




pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


SECRET_KEY = "secret-key"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 120




def hash_password(password:str) -> str:
    """
    Hash a text password.

    Args:
        password: User's plain text password

    Return:
        Hashed password.

    """
    return pwd_context.hash(password)




def verify_password(
        plain_password:str,
        hashed_password:str
        ) -> bool:
    """
    Verify  a plain password a hashed password.

    Args:
        plain_password: Password entered by user.
        hashed_password: password store in database

    Return:
        True if password matches, otherwise false.
    """
    print("Plain password:", plain_password)
    print("Plain password length:", len(plain_password))
    print("Hashed password:", hashed_password)
    return pwd_context.verify(
        plain_password,
        hashed_password
    )



def create_access_token(
        data:dict[str, Any],
        expire_delta:timedelta | None = None
        ) -> str:
    """
    Create a JWT access token.

    Args:
        data: Payload data(example:{"sub":user.email})
        expires_delta: Optional custom expiration time.

    Return:
        Encode JWT token.
    """
    to_encode = data.copy()

    if expire_delta:
        expire = datetime.now(timezone.utc) + expire_delta

    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )

    to_encode.update({"exp":expire})

    encode_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encode_jwt




def decode_access_token(token: str) -> dict[str, Any]:
    """
    Decode and validate a JWT token.

    Args:
        token: JWT access token.

    Returns:
        Decoded payload.

    Raises:
        JWTError: If token is invalid or expired.
    """

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
        options={"verify_exp": False}
    )
    return payload



oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/auth/login"
)




def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )

        email = payload.get("sub")

        if email is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token",
            )

        print("####", email)

        user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

        if user is None:
            raise HTTPException(
                status_code=401,
                detail="User not found",
            )

        return user

    except ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Token has expired",
        )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token",
        )



#role checker dependency

def required_role(role:str):
    def role_checker(current_user:User = Depends(get_current_user)):
        if current_user.role != role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied...."
            )
        return current_user
    return role_checker
