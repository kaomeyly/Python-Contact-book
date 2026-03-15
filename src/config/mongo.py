import os
from pymongo import MongoClient

def collections(name: str):
    username = os.getenv('MONGO_INITDB_ROOT_USERNAME')
    password = os.getenv('MONGO_INITDB_ROOT_PASSWORD')
    host = os.getenv('MONGO_HOST')
    port = os.getenv('MONGO_PORT')
    url = f'mongodb://{username}:{password}@{host}:{port}/'
    client = MongoClient(url)
    return client['contact_book'][name]