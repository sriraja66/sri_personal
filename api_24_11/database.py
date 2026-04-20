from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker,declarative_base
db_url="postgresql+psycopg2://postgres:AcademyRootPassword@localhost:5432/sriraja08"
engine=create_engine(db_url)
session=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base=declarative_base()