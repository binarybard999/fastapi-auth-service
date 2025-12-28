# from passlib.context import CryptContext

# pwd_context = CryptContext(
#     schemes=["bcrypt"],
#     deprecated="auto",
# )


# def hash_password(password: str) -> str:
#     print(f"DEBUG: Hashing password of length {len(password)}")
#     if not password or len(password) < 8:
#         raise ValueError("Password must be at least 8 characters long")
#     return pwd_context.hash(password)


# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     return pwd_context.verify(plain_password, hashed_password)


# from passlib.context import CryptContext

# # Create a password context using bcrypt
# pwd_context = CryptContext(
#     schemes=["bcrypt"],
#     bcrypt__rounds=12,  # optional: sets the cost factor
#     deprecated="auto",
# )


# def hash_password(password: str) -> str:
#     """
#     Hash a password safely using bcrypt.
#     Truncates passwords to 72 bytes if necessary to prevent backend errors.
#     Raises ValueError if password is too short.
#     """
#     if not password or len(password) < 8:
#         raise ValueError("Password must be at least 8 characters long")

#     # bcrypt backend supports up to 72 bytes
#     # encode to UTF-8 and truncate to 72 bytes
#     password_bytes = password.encode("utf-8")[:72]
#     return pwd_context.hash(password_bytes)


# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     """
#     Verify a plain password against a hashed password.
#     Also truncates to 72 bytes before verification.
#     """
#     password_bytes = plain_password.encode("utf-8")[:72]
#     return pwd_context.verify(password_bytes, hashed_password)


import bcrypt


def hash_password(password: str) -> str:
    # Convert string to bytes
    pwd_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt(rounds=12)
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
    return hashed_password.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    password_byte_enc = plain_password.encode("utf-8")
    hashed_password_enc = hashed_password.encode("utf-8")
    return bcrypt.checkpw(password_byte_enc, hashed_password_enc)
