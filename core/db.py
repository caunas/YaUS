from os import getenv

from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker

from dotenv import load_dotenv

from models.urlpointer import Base

load_dotenv()

db_user = getenv("POSTGRES_USER")
db_host = getenv("POSTGRES_HOST", "localhost")
db_password = getenv("POSTGRES_PASSWORD")
db_port = getenv("POSTGRES_PORT", "5432")
db_name = getenv("POSTGRES_DB")

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=db_user,
    password=db_password,
    host=db_host,
    port=int(db_port),
    database=db_name,
)


engine = create_engine(
    DATABASE_URL,
    echo = False,
    )

SessionLocal = sessionmaker(
    autocommit = False, 
    autoflush = False, bind = engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    Base.metadata.create_all(bind=engine)