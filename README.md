# Online Store Management System

A RESTful API for managing categories, products, customers and orders, built with
FastAPI and PostgreSQL. All database access uses raw SQL through Psycopg (without ORM).

## Architecture
`Controller -> Service -> Repository -> PostgreSQL`

| Folder | Responsibility |
|---|---|
| `app/controllers` | API endpoints (routers and controller classes) |
| `app/services` | Business rules |
| `app/repositories` | Raw SQL queries |
| `app/schemas` | Request and response validation |
| `app/models` | Entity classes |
| `app/database` | Database connection and table creation |
| `sql/schema.sql` | Database schema script |
| `screenshots` | API test results |

## Setup

### 1. Get the code and install dependencies
```bash
git clone https://github.com/maheshlak165/OnlineStoreManagementSystem.git
cd OnlineStoreManagementSystem
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Create the PostgreSQL database
Run this in pgAdmin:
```sql
CREATE DATABASE "OnlineStoreManagementDB";
```

### 3. Configure environment variables
Copy `.env.example` to `.env` and enter your PostgreSQL details:
```env
DATABASE_NAME=OnlineStoreManagementDB
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_USERNAME=postgres
DATABASE_PASSWORD=your_password
```

### 4. Execute the schema script
The application runs `sql/schema.sql` automatically at startup and creates the tables.
You can also run it manually in the pgAdmin Query Tool.

### 5. Start the application
```bash
uvicorn app.main:application --reload
```

### 6. Open Swagger UI
http://127.0.0.1:8000/docs

## API endpoints

### Product endpoints
| Method | Endpoint | Description |
|---|---|---|
| POST | `/products/` | Create product |
| GET | `/products/` | Retrieve all products |
| GET | `/products/{id}` | Retrieve product by ID |
| PUT | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |
| GET | `/products/category/{category_id}` | Retrieve products by category |

### Category endpoints
| Method | Endpoint | Description |
|---|---|---|
| POST | `/categories/` | Create category |
| GET | `/categories/` | Retrieve all categories |
| GET | `/categories/{id}` | Retrieve category by ID |
| PUT | `/categories/{id}` | Update category |
| DELETE | `/categories/{id}` | Delete category |

### Customer endpoints
| Method | Endpoint | Description |
|---|---|---|
| POST | `/customers/` | Register customer |
| GET | `/customers/` | Retrieve all customers |
| GET | `/customers/{id}` | Retrieve customer by ID |
| PUT | `/customers/{id}` | Update customer |
| DELETE | `/customers/{id}` | Delete customer |

### Order endpoints
| Method | Endpoint | Description |
|---|---|---|
| POST | `/orders/` | Create order |
| GET | `/orders/` | Retrieve all orders |
| GET | `/orders/{id}` | Retrieve order by ID |
| GET | `/orders/customer/{customer_id}` | Retrieve customer orders |
| PATCH | `/orders/{id}/status` | Update order status |
| PATCH | `/orders/{id}/cancel` | Cancel order |

## Business rules
- An order needs an existing customer and at least one product.
- Ordered quantity cannot exceed available stock.
- The server calculates the order total.
- Order creation and stock reduction happen in one transaction.
- Order status can only move forward: Pending, Confirmed, Processing, Shipped, Delivered.
- Only Pending or Confirmed orders can be cancelled. Cancelling restores stock.
