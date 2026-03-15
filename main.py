from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from src.controllers.contact import contact_router
import os

load_dotenv()

app_env = os.getenv('APP_ENV')

app = FastAPI(
    title='Contact Book',
    version='1.0.0',
    description='All API endpoints related to contact book application',
    docs_url='/meyly-docs' if app_env == 'local' else None,
    redoc_url='/meyly-redoc' if app_env == 'local' else None
)
# app.mount('/uploads', StaticFiles(directory='uploads')) 


app.include_router(contact_router)
