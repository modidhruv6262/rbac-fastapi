from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserResponse, UserRoleUpdate
from app.api.deps import require_permission
from app.core.permissions import Permission
from app.db.session import get_db


router = APIRouter(prefix="/superadmin", tags=["Superadmin"])



@router.patch("/users/{user_id}/role", response_model=UserResponse)

def update_user_role(user_id: int,payload: UserRoleUpdate,
    current_user: User = Depends(require_permission(Permission.ROLES_ASSIGN)),db: Session = Depends(get_db)):
    
    target_user = db.query(User).filter(User.id == user_id).first()
    
    if not target_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    

    if target_user.id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You cannot change your own role",
        )
        

    target_user.role = payload.role
    db.commit()
    db.refresh(target_user)
    return target_user


@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)

def delete_user(user_id: int,current_user: User = Depends(require_permission(Permission.USERS_DELETE)),db: Session = Depends(get_db)):
    
    target_user = db.query(User).filter(User.id == user_id).first()
    
    if not target_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")


    if target_user.id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You cannot delete your own account",
        )
        
        
        
    db.delete(target_user)
    db.commit()
