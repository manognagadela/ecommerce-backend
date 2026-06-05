from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# ── DATA STORAGE ──
products = []
categories = []
cart = []
orders = []
product_id_counter = 1
category_id_counter = 1
order_id_counter = 1

# ── MODELS ──
class Product(BaseModel):
    name: str
    price: float
    category: str

class Category(BaseModel):
    name: str

# ── HOME ──
@app.get("/")
def home():
    return {"message": "Welcome to the shop API"}

# ── PRODUCTS ──
@app.get("/products")
def get_products():
    return products

@app.get("/products/{id}")
def get_product(id: int):
    for p in products:
        if p["id"] == id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")

@app.post("/products")
def create_product(product: Product):
    global product_id_counter
    new_product = {"id": product_id_counter, **product.dict()}
    products.append(new_product)
    product_id_counter += 1
    return new_product

@app.put("/products/{id}")
def update_product(id: int, product: Product):
    for i, p in enumerate(products):
        if p["id"] == id:
            products[i] = {"id": id, **product.dict()}
            return products[i]
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{id}")
def delete_product(id: int):
    for i, p in enumerate(products):
        if p["id"] == id:
            products.pop(i)
            return {"message": "Product deleted"}
    raise HTTPException(status_code=404, detail="Product not found")

# ── CATEGORIES ──
@app.get("/categories")
def get_categories():
    return categories

@app.post("/categories")
def create_category(category: Category):
    global category_id_counter
    new_cat = {"id": category_id_counter, **category.dict()}
    categories.append(new_cat)
    category_id_counter += 1
    return new_cat

# ── CART ──
@app.get("/cart")
def get_cart():
    return cart

@app.post("/cart/add/{product_id}")
def add_to_cart(product_id: int):
    for p in products:
        if p["id"] == product_id:
            for item in cart:
                if item["product_id"] == product_id:
                    item["quantity"] += 1
                    return cart
            cart.append({"product_id": product_id, "name": p["name"], "quantity": 1})
            return cart
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/cart/remove/{product_id}")
def remove_from_cart(product_id: int):
    for i, item in enumerate(cart):
        if item["product_id"] == product_id:
            cart.pop(i)
            return {"message": "Removed from cart"}
    raise HTTPException(status_code=404, detail="Item not in cart")

# ── ORDERS ──
@app.post("/orders")
def create_order():
    global order_id_counter
    if not cart:
        raise HTTPException(status_code=400, detail="Cart is empty")
    order = {"id": order_id_counter, "items": cart.copy(), "status": "placed"}
    orders.append(order)
    order_id_counter += 1
    cart.clear()
    return order

@app.get("/orders")
def get_orders():
    return orders

@app.get("/orders/{id}")
def get_order(id: int):
    for o in orders:
        if o["id"] == id:
            return o
    raise HTTPException(status_code=404, detail="Order not found")