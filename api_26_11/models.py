database import base
sqlalchemy import Column, Integer, String, Boolean,Float,Integer
class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
    is_active = Column(Boolean, default=True)
