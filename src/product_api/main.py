from enum import Enum

from fastapi import FastAPI, HTTPException, Query,Response
from pydantic import BaseModel, Field

app = FastAPI(title="Noor Foods Products API")


@app.get("/")
def read_root():
    return {
        "app": "Noor Foods Products API",
        "docs": "/docs"
    }


class Category(str, Enum):
    rice = "rice"
    oil = "oil"
    spices = "spices"
    flour = "flour"


class NewProduct(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    price: int = Field(gt=0)
    category: Category
    in_stock: int = Field(default=0, ge=0)

class Product(BaseModel):
    id: str
    name: str
    price: int
    category: Category
    in_stock: int

class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=80)
    price: int | None = Field(default=None, gt=0)
    category: Category | None = None
    in_stock: int | None = Field(default=None, ge=0)


class Summary(BaseModel):
    product_count: int
    stock_value: int
    by_category: dict[str, int]

PRODUCTS = {
    "P101": Product(
        id="P101",
        name="Basmati rice 5kg",
        price=2400,
        category=Category.rice,
        in_stock=40
    ),

    "P102": Product(
        id="P102",
        name="Cooking oil 1L",
        price=650,
        category=Category.oil,
        in_stock=0
    ),

    "P103": Product(
        id="P103",
        name="Red chilli powder 200g",
        price=320,
        category=Category.spices,
        in_stock=120
    ),

    "P104": Product(
        id="P104",
        name="Sella rice 10kg",
        price=4600,
        category=Category.rice,
        in_stock=15
    )
}
next_product_number = 105

def find_product(product_id: str):
    product = PRODUCTS.get(product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail=f"Product {product_id} not found"
        )

    return product

@app.get("/products")
def get_products(
    category: Category | None = None,
    max_price: int | None = Query(default=None, gt=0),
    limit: int = Query(default=10, ge=1)
):
    products = list(PRODUCTS.values())

    if category is not None:
        products = [
            product for product in products
            if product.category == category
        ]

    if max_price is not None:
        products = [
            product for product in products
            if product.price <= max_price
        ]

    return products[:limit]

@app.get("/products/{product_id}")
def get_product(product_id: str):
    return find_product(product_id)

@app.post("/products", status_code=201)
def create_product(new_product: NewProduct):
    global next_product_number

    product_id = f"P{next_product_number}"

    product = Product(
        id=product_id,
        **new_product.model_dump()
    )

    PRODUCTS[product_id] = product

    next_product_number += 1

    return product
@app.patch("/products/{product_id}")
def update_product(product_id: str, product_update: ProductUpdate):
    product = find_product(product_id)

    update_data = product_update.model_dump(exclude_unset=True)

    updated_product = product.model_copy(update=update_data)

    PRODUCTS[product_id] = updated_product

    return updated_product

@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: str):
    product = find_product(product_id)

    if product.in_stock > 0:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete product because stock is still available"
        )

    del PRODUCTS[product_id]

    return Response(status_code=204)
@app.get("/summary", response_model=Summary)
def get_summary():
    product_count = len(PRODUCTS)

    stock_value = 0

    by_category = {}

    for product in PRODUCTS.values():
        stock_value += product.price * product.in_stock

        category = product.category.value

        if category not in by_category:
            by_category[category] = 0

        by_category[category] += 1

    return Summary(
        product_count=product_count,
        stock_value=stock_value,
        by_category=by_category
    )

@app.get("/health")
def health_check():
    return {"status": "ok"}