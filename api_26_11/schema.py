from pydantic import BaseModel
class productCreate(BaseModel):
    name: str
    price: float
 