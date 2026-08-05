from fastapi import FastAPI,APIRouter,Depends,UploadFile
import os
from source.helpers.config import get_Settings,settings
from source.controllers import DataController
data_router=APIRouter(
    prefix="/api/v1/data",
    tags=["api/v1","data"],
)
@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile, appset: settings = Depends(get_Settings)):
    is_valid = DataController().validate_upload_file(file=file)
    return is_valid
