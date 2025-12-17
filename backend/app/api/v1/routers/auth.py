from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.user import UserCreate, UserOut
from app.services.auth_service import AuthService

router = APIRouter()

# 1. Dependency function to get the AuthService instance (injected with DB)
def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    """Returns an AuthService instance initialized with the current DB session."""
    return AuthService(db=db) 

# 2. Dependency function to get the current user (injected with AuthService)
# This solves the NameError by injecting the service first.
def get_current_user_dependency(service: AuthService = Depends(get_auth_service)):
    """Returns the current authenticated user by calling the service method."""
    # Assuming get_current_user is a method that handles token validation and returns UserOut
    return service.get_current_user()


@router.post("/register", response_model=UserOut)
def register(user: UserCreate, service: AuthService = Depends(get_auth_service)):
    if service.user_exists(user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    return service.register_user(user)

@router.post("/login")
def login(user: UserCreate, service: AuthService = Depends(get_auth_service)):
    token = service.authenticate_user(user.email, user.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": token, "token_type": "bearer"}

@router.get("/profile", response_model=UserOut)
# Now use the new dependency to get the authenticated user
def get_profile(current_user: UserOut = Depends(get_current_user_dependency)):
    return current_user

@router.put("/profile", response_model=UserOut)
# Inject both the user and the service
def update_profile(
    user: UserCreate,
    current_user: UserOut = Depends(get_current_user_dependency),
    service: AuthService = Depends(get_auth_service)
):
    return service.update_user(current_user.id, user)