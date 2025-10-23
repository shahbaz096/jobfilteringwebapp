@"
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DB_URL = os.environ.get('DATABASE_URL')
    if DB_URL:
        SQLALCHEMY_DATABASE_URI = DB_URL
    else:
        SQLALCHEMY_DATABASE_URI = 'sqlite:///jobs.db'
"@ > config.py
