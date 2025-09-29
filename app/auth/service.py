from typing import Optional

import bcrypt
from flask_jwt_extended import create_access_token
from sqlalchemy.exc import SQLAlchemyError

from ..extensions import db
from ..models import User


def hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()


def check_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())


def create_user(email: str, password: str) -> User:
    user = User(email=email, password=hash_password(password))
    db.session.add(user)
    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise
    return user


def authenticate(email: str, password: str) -> Optional[str]:
    user = User.query.filter_by(email=email).first()
    if user and check_password(password, user.password):
        return create_access_token(
            identity=str(user.id),
            additional_claims={"email": user.email},
        )
    return None
