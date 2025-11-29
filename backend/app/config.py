import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'change-me')
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://mongo:27017/inventorysync')
    JWT_SECRET = os.getenv('JWT_SECRET', 'jwt-change-me')
    JWT_ALGORITHM = 'HS256'
