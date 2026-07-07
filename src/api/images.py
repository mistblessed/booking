from fastapi import APIRouter, UploadFile

from src.services.image import ImageService

router_images = APIRouter(prefix="/images", tags=["Изображения отелей"])


@router_images.post("")
def upload_image(file: UploadFile):
    ImageService().upload_image(file)
    return {'status': "ok"}
