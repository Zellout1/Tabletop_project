import os
from dotenv import load_dotenv
from sqlalchemy import URL

load_dotenv()


class Config:
    SQLALCHEMY_DATABASE_URI = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5433")),
        database=os.getenv("DB_NAME")
    )

    SECRET_KEY = os.getenv("SECRET_KEY")


    SQLALCHEMY_TRACK_MODIFICATIONS = False