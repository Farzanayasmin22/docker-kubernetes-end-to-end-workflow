
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from itertools import count
import httpx
import os

app = FastAPI(title="Order Service")

# Service URLs
PRODUCT_SERVICE_URL = os.getenv(
    "PRODUCT_SERVICE_URL",
    "http://localhost:8000"
)

USER_SERVICE_URL = os.getenv(
    "USER_SERVICE_URL",
    "http://localhost:8002"
)

# Temporary in-memory storage
orders = {}
order_id_counter = count(1)


class OrderRequest(BaseModel):
    user_id: int
    product_id: int
    quantity: int


@app.get("/")
def home():
    return {"message": "Welcome to Order Service"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# Create an order
@app.post("/orders")
async def create_order(order: OrderRequest):

    if order.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than zero"
        )

    timeout = httpx.Timeout(5.0)

    async with httpx.AsyncClient(timeout=timeout) as client:

        try:
            # Check whether user exists
            user_response = await client.get(
                f"{USER_SERVICE_URL}/users/{order.user_id}"
            )

            if user_response.status_code == 404:
                raise HTTPException(
                    status_code=404,
                    detail="User not found"
                )

            user_response.raise_for_status()
            user_data = user_response.json()

            # Check whether product exists
            product_response = await client.get(
                f"{PRODUCT_SERVICE_URL}/products/{order.product_id}"
            )

            if product_response.status_code == 404:
                raise HTTPException(
                    status_code=404,
                    detail="Product not found"
                )

            product_response.raise_for_status()
            product_data = product_response.json()

        except HTTPException:
            raise

        except httpx.RequestError:
            raise HTTPException(
                status_code=503,
                detail="Unable to connect to another service"
            )

        except httpx.HTTPStatusError:
            raise HTTPException(
                status_code=502,
                detail="Another service returned an error"
            )

    total_price = product_data["price"] * order.quantity

    order_id = next(order_id_counter)

    new_order = {
        "id": order_id,
        "user_id": user_data["id"],
        "user_name": user_data["name"],
        "product_id": product_data["id"],
        "product_name": product_data["name"],
        "quantity": order.quantity,
        "total_price": total_price
    }

    orders[order_id] = new_order

    return new_order


# Get all orders
@app.get("/orders")
def get_orders():
    return list(orders.values())


# Get an order by ID
@app.get("/orders/{order_id}")
def get_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")

    return orders[order_id]


# Delete an order
@app.delete("/orders/{order_id}")
def delete_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")

    del orders[order_id]

    return {"message": "Order deleted successfully"}
