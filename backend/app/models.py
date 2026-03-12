from pydantic import BaseModel

class Product(BaseModel):
    id: int
    name: str
    price: float
    image: str  # добавляем поле image

class CartItem(BaseModel):
    product_id: int
    quantity: int