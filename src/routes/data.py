from fastapi import FastAPI, APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse
import os
from src.helpers.config import get_settings, Settings
from src.controllers import DataController ,projectController ,ProcessController
import aiofiles
from src.moedels import ResponseSignal
import logging 
from src.schemes.data import ProcessRequest


logger =logging.getLogger('uvicorn.error')
data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1", "data"],
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile, app_settings: Settings = Depends(get_settings)):
    
    data_controller=DataController()
    is_vaild, result_singl =data_controller.validate_file(file=file)
    if not is_vaild:
        return JSONResponse(content={"signal": result_singl}, status_code=status.HTTP_400_BAD_REQUEST)

    if not file.filename:
        return JSONResponse(content={"signal":ResponseSignal.FILE_UPLOADED_FAILED.value}, status_code=status.HTTP_400_BAD_REQUEST)


    project_dir_path = projectController().get_project_path(project_id=project_id)
    file_path,file_id=data_controller.generate_unique_filepath(
        original_filename=file.filename,
        project_id=project_id
    )

    try:
        async with aiofiles.open(file_path, "wb") as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNCK_SIZE):
                await f.write(chunk)
    except Exception as e:
        logger.error(f"Erorr while uploading file :{e}")
        return JSONResponse(content=
                             {"signal":ResponseSignal.FILE_UPLOADED_FAILED.value},
                            status_code=status.HTTP_400_BAD_REQUEST)



    return JSONResponse(content={"signal": ResponseSignal.FILE_UPLOADED_SUCCESS.value 
                                 ,"file_id":file_id
                                })

@data_router.post("/process/{project_id}")
async def process_endpoint(project_id:str,process_request:ProcessRequest):

    # chunk_size and overlap_size are Optional in the schema, so they might be None
    # we use "or" to fallback to default values to satisfy the type checker

    chunk_size = process_request.chunk_size or 100      
    overlap_size = process_request.overlap_size or 20
    file_id=process_request.file_id

    process_controller=ProcessController(project_id=project_id)
    file_content=process_controller.get_file_content(file_id=file_id)

    file_chuncks=process_controller.process_file_content(
        file_content=file_content,
        file_id=file_id,
        chunk_size=chunk_size,
        overlap_size=overlap_size
    )

    if file_chuncks is None or len (file_chuncks)==0:
        return JSONResponse(
            content={
                "signal":ResponseSignal.PROCESSING_FALIED.value
                },
            status_code=status.HTTP_400_BAD_REQUEST)
    return file_chuncks