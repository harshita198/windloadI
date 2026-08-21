import os

from fastapi import APIRouter, UploadFile, File

from backend.models.model import UploadResponse


router = APIRouter(
    prefix="/upload",
    tags=["File Upload"]
)


UPLOAD_FOLDER = "backend/uploads"


os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@router.post(
    "/file",
    response_model=UploadResponse
)
async def upload_file(
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )


    contents = await file.read()


    with open(file_path, "wb") as f:

        f.write(contents)


    return UploadResponse(

        filename=file.filename,

        message="File uploaded successfully",

        status="success"
    )