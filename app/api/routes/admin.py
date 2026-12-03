from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.api.deps import require_permission
from app.core.permissions import Permission
from app.db.session import get_db
from app.models.user import ROle, User
from app.schemas.user import UserResponse, UserStatusUpdate

router = APIRouter(prefix="/admin", tags=["Admin"])



@router.get("/users", response_model=list[UserResponse])
def list_users(skip: int = Query(default=0, ge=0),limit: int = Query(default=20, ge=1, le=100),current_user: User = Depends(require_permission(Permission.USERS_READ)),db: Session = Depends(get_db)):
    return db.query(User).offset(skip).limit(limit).all()




@router.patch("/users/{user_id}/status", response_model=UserResponse)
def update_user_status(user_id: int,payload: UserStatusUpdate,
    current_user: User = Depends(require_permission(Permission.USERS_MANAGE)),db: Session = Depends(get_db)):
    
    target_user = db.query(User).filter(User.id == user_id).first()
    if not target_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if target_user.id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You cannot change your own status",
        )


    if current_user.role == ROle.ADMIN and target_user.role != ROle.USER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admins can only manage regular users",
            
        )

    target_user.is_active = payload.is_active
    db.commit()
    db.refresh(target_user)
    return target_user
