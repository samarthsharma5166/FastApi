from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql+psycopg://postgres:strongpassword@localhost:5432/prj1"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)