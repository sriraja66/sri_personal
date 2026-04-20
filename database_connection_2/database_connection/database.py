from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL = "postgresql+psycopg2://postgres:AcademyRootPassword@localhost:5432/Products_11"
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker (autocommit=False,bind=engine,autoflush=False)

Base = declarative_base() 