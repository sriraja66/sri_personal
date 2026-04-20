from fastapi import FastAPI
from database import SessionLocal ,engine
from model import Product 
from database import Base 
from schema import ProductCreate


def create_table():
    Base.metadata.create_all(bind=engine)
def start_application():
    app = FastAPI()
    create_table()
    return app 
app = start_application()


@app.get("/home")
def home():
    db = SessionLocal()
    val = db.query(Product).all()
    db.close()
    return val 


@app.get("/product/{product_id}")
def get_product_by_id(product_id : int):
    db = SessionLocal()
    val = db.query(Product).get(product_id)
    db.close()
    return val or {"messege":"product not found"}



@app.post("/product")
def create_product(product:ProductCreate):
    db = SessionLocal()
    new_product = Product(
       product_name = product.name ,
       price =  product.price 
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    db.close()
    return new_product
