from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker, declarative_base
import psycopg
from psycopg.rows import dict_row
import time
from .config import Settings


SQLALCHEMY_DATABASE_URL = f"postgresql+psycopg://{Settings.database_username}:{Settings.database_password}@{Settings.database_hostname}:{Settings.database_port}/{Settings.database_name}"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# while True:
#
#    try:
#        conn = psycopg.connect(host=Settings.database_hostname, dbname=Settings.database_name, user=Settings.database_username, password=Settings.database_password, row_factory=dict_row)
#        cursor = conn.cursor()
#        print("Database connection was successful!")
#       break
#    except Exception as error:
#        print("Connecting to database failed")
#        print("Error: ", error)
#        time.sleep(2)