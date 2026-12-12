
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from itertools import count

app = FastAPI(title="Product Service")

# Temporary in-memory storage
products = {}
product_id_counter = count(1)


class Product(BaseModel):
    name: str
    description: str
    price: float
    stock: int


@app.get("/")
def home():
    return {"message": "Welcome to Product Service"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# Create a product
@app.post("/products")
def create_product(product: Product):
    product_id = next(product_id_counter)

    products[product_id] = {
        "id": product_id,
        **product.model_dump()
    }

    return products[product_id]


# Get all products
@app.get("/products")
def get_products():
    return list(products.values())


# Get a product by ID
@app.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")

    return products[product_id]


# Update a product
@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")

    products[product_id] = {
        "id": product_id,
        **product.model_dump()
    }

    return products[product_id]


# Delete a product
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")

    del products[product_id]

    return {"message": "Product deleted successfully"}
