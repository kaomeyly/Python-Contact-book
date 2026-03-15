import os
import cloudinary
from cloudinary.uploader import upload # type: ignore
from fastapi import UploadFile


def to_cloudinary(file: UploadFile):
    cloudinary.config(
        cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
        api_key=os.getenv("CLOUDINARY_API_KEY"),
        api_secret=os.getenv("CLOUDINARY_API_SECRET"),
        secure=True
    )
