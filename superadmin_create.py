from getpass import getpass
from app.core.security import hash_password
from app.models.user import ROle, User
from app.db.base import Base
from app.db.session import SessionLocal, engine

def main():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    
    try:
        email = input("Superadmin email: ").strip()
        full_name = input("Full name: ").strip()
        password = getpass("Password: ")
        
        
        if db.query(User).filter(User.email == email).first():
            print("A user with this email already exists.")
            return

        superadmin = User(email=email,full_name=full_name,hashed_password=hash_password(password),role=ROle.SUPERADMIN)
        db.add(superadmin)
        db.commit()
        print(f"Superadmin created: {email}")
    finally:
        db.close()


if __name__ == "__main__":
    main()