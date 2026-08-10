from fastapi import FastAPI,APIRouter,Depends,UploadFile,status
from fastapi.responses import JSONResponse
import os
from source.models import responsesignal
from source.helpers.config import get_Settings,settings
from source.controllers import DataController,projectcontroller,processcontroller
from .schema.data import processreq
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
@data_router.post("/process/{project_id}")
async def processendpoint(project_id:str,process_re:processreq):
    fileid=process_re.file_id
    chunk_size=process_re.chunk_size
    chunk_overlap=process_re.overlap_size
    process_controller=processcontroller(project_id=project_id)
    file_content=process_controller.get_filecontent(file_id=fileid)
    file_chunks=process_controller.process_filecontent(file_content=file_content,file_id=fileid,chun_size=chunk_size,chunk_overlap=chunk_overlap)
    if file_chunks is None or len(file_chunks)==0:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal":responsesignal.processing_field.value
            }
        )
    return file_chunks

