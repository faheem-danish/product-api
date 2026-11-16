
# Noor Foods Products API

## Project Description

Noor Foods Products API is a REST API built using Python and FastAPI to manage products in a food inventory system.

It allows users to view, add, update, and delete products. It also provides inventory summaries and product filtering.

Product information is stored in an in-memory Python dictionary.

## Features

- View all products.
- Filter products by category.
- Filter products by maximum price.
- Limit the number of products returned.
- View a single product by ID.
- Add new products with automatically generated IDs.
- Update products using PATCH.
- Delete products when stock is zero.
- View inventory summary.
- Calculate total stock value.
- Check API health status.
- Validate input data using Pydantic.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX
- Ruff

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Enter the project directory

```bash
cd products-api
```

### 3. Install dependencies

```bash
uv sync
```

## Run the API

Start the development server:

```bash
uv run fastapi dev
```

Open the application in your browser:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

## Run Tests

Run automated tests using:

```bash
uv run pytest
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Check API health |
| GET | `/products` | Get all products |
| GET | `/products?category=rice` | Filter by category |
| GET | `/products?max_price=3000` | Filter by maximum price |
| GET | `/products/{product_id}` | Get product by ID |
| POST | `/products` | Create a new product |
| PATCH | `/products/{product_id}` | Update a product |
| DELETE | `/products/{product_id}` | Delete a product |
| GET | `/summary` | Get inventory summary |

## Product Categories

The API supports four categories:

- rice
- oil
- spices
- flour

## Initial Products

| Product ID | Product Name | Price (PKR) | Category | Stock |
|---|---|---:|---|---:|
| P101 | Basmati rice 5kg | 2400 | rice | 40 |
| P102 | Cooking oil 1L | 650 | oil | 0 |
| P103 | Red chilli powder 200g | 320 | spices | 120 |
| P104 | Sella rice 10kg | 4600 | rice | 15 |

## Business Rules

- Product name must contain between 2 and 80 characters.
- Product price must be greater than zero.
- Stock quantity cannot be negative.
- New products receive automatically generated IDs.
- Product IDs are not reused after deletion.
- Products with available stock cannot be deleted.
- Deleting a product with stock returns HTTP 409.
- Deleting a product with zero stock returns HTTP 204.
- Missing products return HTTP 404.
- Invalid input data returns HTTP 422.

## Data Storage

Products are stored in a Python dictionary in memory.

Data is temporary and resets when the application restarts.

## Author

Developed as a FastAPI learning project for Noor Foods inventory management.
