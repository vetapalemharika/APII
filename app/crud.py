from sqlalchemy.orm import Session
from . import models, schemas
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_users(db: Session):
    return db.query(models.User).all()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(name=user.name, email=user.email, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    if user:
        db.delete(user)
        db.commit()
    return user

def update_user(db: Session, user_id: int, user_data: schemas.UserCreate):
    user = get_user(db, user_id)
    if user:
        user.name = user_data.name
        user.email = user_data.email
        user.password = pwd_context.hash(user_data.password)
        db.commit()
        db.refresh(user)
    return user

def search_users(db: Session, name: str):
    return db.query(models.User).filter(models.User.name.contains(name)).all()

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if user and pwd_context.verify(password, user.password):
        return user
    return None
