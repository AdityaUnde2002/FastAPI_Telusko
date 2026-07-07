from fastapi import FastAPI
from models import Product
app = FastAPI()

@app.get("/")
def greet(): 
    return("Hello world")

Products = [
    Product(id=1, name="Laptop", description="A high-performance laptop", price=999.99, quantity=10),
    Product(id=2, name="Phone", description="A latest smartphone", price=599.99, quantity=20),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=15),
    Product(id=4, name="Monitor", description="A 4K monitor", price=299.99, quantity=5)
]
@app.get("/products")
def get_all_products():
    return Products

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in Products:
        if product.id == id:
            return product
    return {"error": "Product not found"}


@app.post("/product")
def add_product(product: Product):
    Products.append(product)
    return product

@app.put("/product/{id}")
def update_product(id: int, updated_product: Product):
    for index, product in enumerate(Products):
        if product.id == id:
            Products[index] = updated_product
            return updated_product

    return {"error": "Product not found"}

@app.delete("/product")
def delete_product(id : int):
    for i in range(len(Products)):
        if Products[i].id == id:
            del Products[i]
            return {"message": f"Product {id} deleted successfully"}
    
    return {"error": "Product not found"}
