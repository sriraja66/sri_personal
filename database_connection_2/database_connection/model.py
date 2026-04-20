from database import Base
from sqlalchemy import Column,String,Integer ,Float 

class Product (Base):
    __tablename__ = "product"
    product_name = Column(String)
    product_id = Column(Integer,primary_key=True) 
    price = Column (Float)
