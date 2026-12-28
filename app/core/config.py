import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = 'Car Price API'
    API_KEY = os.getenv('API_KEY')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY')
    JWT_ALGORITHM = 'HS256'
    RDIS_URL = os.getenv('RDIS_URL')
    MODEL_PATH = 'app/models/model.pkl'

settings = Settings()
