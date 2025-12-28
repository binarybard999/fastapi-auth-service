from fastapi import FastAPI
from app.api import auth
from app.core.config import settings

app = FastAPI(title="Auth Service", version="1.0.0")

# from passlib.context import CryptContext

# from passlib.handlers.bcrypt import bcrypt

# bcrypt._set_backend("bcrypt", dryrun=True)


# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# print(pwd_context.hash("12345678"))



@app.on_event("startup")
def startup_check():
    assert settings.JWT_SECRET, "JWT_SECRET is not set"
    assert settings.DATABASE_URL, "DATABASE_URL is not set"


app.include_router(auth.router, prefix="/api/v1/auth")
