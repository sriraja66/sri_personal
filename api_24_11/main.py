from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from database import session, Base, engine
from models import Product
from schema import ProductCreate
def create_tables():
    Base.metadata.create_all(bind=engine)
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
def start_application():
    app = FastAPI()
    create_tables()
    return app
app = start_application()
@app.get("/")
def home(db: Session = Depends(get_db)):
    return db.query(Product).all()
@app.get("/products/{id}")
def get_product(id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
@app.post("/products")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product
@app.put("/update_products/{id}")
def update_product(id: int, product: ProductCreate, db: Session = Depends(get_db)):
    updated_product = db.query(Product).filter(Product.id == id).first()
    if not updated_product:
        raise HTTPException(status_code=404, detail="Product not found")
    updated_product.name = product.name
    updated_product.description = product.description
    updated_product.price = product.price
    updated_product.quantity = product.quantity
    db.commit()
    db.refresh(updated_product)
    return {"message": "Product Updated Successfully"}

@app.delete("/delete_products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    deleted_product = db.query(Product).filter(Product.id == id).first()
    if not deleted_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(deleted_product)
    db.commit()
    return {"message": "Product Deleted Successfully"}









