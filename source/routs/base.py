from fastapi import FastAPI,APIRouter,Depends
import os
from source.helpers.config import get_Settings,settings
baserouter=APIRouter(
    prefix="/api/v1",
    tags=["api_v1"]
)



@baserouter.get("/")
async def welcome(appset:settings=Depends(get_Settings)):
    appn=appset.APP_NAME
    return {
        "app name":appn
    }