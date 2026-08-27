from os import getenv

from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker

from dotenv import load_dotenv

load_dotenv()

db_user = getenv("DB_USER")
db_password = getenv("DB_PASSWORD")
db_host = getenv("DB_HOST")
db_port = getenv("DB_PORT", "5432")
db_name = getenv("DB_NAME")

DATABASE_URL = URL.create(
    drivername = "postgresql+psycopg2",
    username = db_user,
    password = db_password,
    host = db_host,
    port = int(db_port),
    database = db_name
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
