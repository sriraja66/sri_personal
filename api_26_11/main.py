from fastapi import FastAPI
from database import Base, engine, SessionLocal
import models   

def create_table():
    Base.metadata.create_all(bind=engine)

def start_application():
    app = FastAPI()
    create_table()  
    return app

app = start_application()

@app.get("/")
def home():
    db = SessionLocal()
    val = db.query(models.MyProduct).all()
    db.close()
    return val
