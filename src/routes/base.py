from fastapi import FastAPI, APIRouter
import os


base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)

@base_router.get("/")
async def welcome():
    app_name = os.getenv("APP_NAME")
    return {
        "app_name": app_name,
        "message": "Welcome to the RAG API!"
    }