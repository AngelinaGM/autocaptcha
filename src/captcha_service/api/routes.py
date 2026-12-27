import os
import secrets
import json

from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from captcha_service.services.engine import captcha_resolution

security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    expected_token = os.getenv("SERVICE_API_KEY")

    if not expected_token or not secrets.compare_digest(
        credentials.credentials,
        expected_token
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid API token"
        )

router = APIRouter()

@router.post("/analyze")
async def analyze(
    payload: dict,
    _: None = Depends(verify_token)
    ):
    return json.loads(captcha_resolution(payload))