from fastapi import FastAPI,APIRouter
import os
baserouter=APIRouter(
    prefix="/api/v1",
    tags=["api_v1"]
)



@baserouter.get("/")
async def welcome():
    appn=os.getenv("APP_NAME")
    return {
        "app name":appn
    }