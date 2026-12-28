from dotenv import load_dotenv
from fastapi import FastAPI
from captcha_service.api.routes import router

load_dotenv()

app = FastAPI(
    title="Captcha Service",
    version="1.0.0"
)

app.include_router(router, prefix="/api/v1")