# backend/app/utils/security.py
import os
from fastapi import HTTPException, status

def verify_token(token: str):
    expected_token = os.getenv("API_TOKEN")
    if not expected_token or token != expected_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return {"username": "admin", "role": "admin"}
