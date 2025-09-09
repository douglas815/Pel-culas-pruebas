import bcrypt
from sqlalchemy.orm import Session
from app.models.user_model import User
from app.dtos.user import UserCreate
from fastapi import HTTPException, status


# utils
def hash_password(password: str) -> str:
    """Encripta la contraseña con bcrypt"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifica si la contraseña es correcta"""
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))


# CRUD 
def create_user(db: Session, user: UserCreate):
    """Crear un nuevo usuario con validación de email único"""
    # Verificar si el correo ya existe
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo ya está registrado"
        )

    db_user = User(
        nombre=user.nombre,
        email=user.email,
        contrasena=hash_password(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users(db: Session):
    """Obtener todos los usuarios"""
    return db.query(User).all()


def get_user(db: Session, user_id: int):
    """Obtener un usuario por ID"""
    return db.query(User).filter(User.id == user_id).first()


def delete_user(db: Session, user_id: int):
    """Eliminar un usuario por ID"""
    user = get_user(db, user_id)
    if user:
        db.delete(user)
        db.commit()
    return user


def authenticate_user(db: Session, email: str, password: str):
    """Autenticación de usuario con bcrypt"""
    user = db.query(User).filter(User.email == email).first()
    if user and verify_password(password, user.contrasena):  # 👈 usamos 'contrasena'
        return user
    return None
