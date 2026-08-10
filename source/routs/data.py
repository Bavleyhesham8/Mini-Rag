from fastapi import FastAPI,APIRouter,Depends,UploadFile,status
from fastapi.responses import JSONResponse
import os
from source.models import responsesignal
from source.helpers.config import get_Settings,settings
from source.controllers import DataController,projectcontroller
import aiofiles
import logging
logger=logging.getLogger('uvicorn error')
data_router=APIRouter(
    prefix="/api/v1/data",
    tags=["api/v1","data"],
)
@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile, appset: settings = Depends(get_Settings)):
    is_valid,ressig = DataController().validate_upload_file(file=file)
    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "check":is_valid,
                "massage":ressig
            }
        )

    projectdir=projectcontroller().get_projectpath(projectid=project_id)
    file_path,file_id=DataController().gen_filename(
        orgfilename=file.filename,
        projectid=project_id
    )


    try:
        async with aiofiles.open(file_path,"wb")as f:
            while chunk:= await file.read(appset.file_chunksize):
                await f.write(chunk)
    except Exception as e:
        logger.error(f"error loading file: {e}")
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "check":is_valid,
                "massage":responsesignal.filefailed.value
            }
        )
    
    return {
        "check":is_valid,
        "massage":responsesignal.rightfile.value,
        "file id":file_id
    }
