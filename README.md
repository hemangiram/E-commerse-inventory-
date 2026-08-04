# 🐍 Python & Git 2-Day Developer Assessment Task

Welcome! This repository contains the candidate instructions for your **2-Day Technical Assessment Task**.

---

## 📌 Candidate Profile & Assessment Overview
- **Target Role**: Junior Python Developer (~1 year of experience, including internship).
- **Duration**: 2 Days (Estimated 12–16 working hours).
- **Objective**: Evaluate practical capabilities in Python 3.10+, REST API design, business logic validation, automated unit/integration testing, batch data processing, and hands-on Git version control.

---

## 🎯 Task Scenario: E-Commerce Inventory & Order Management Service
You are tasked with building/extending a backend RESTful service for managing store inventory, processing customer orders, parsing batch CSV files, and computing sales analytics.

---

## 🛠️ Tech Stack & Prerequisites
- **Language**: Python 3.10+
- **API Framework**: FastAPI (Recommended) or Flask
- **Data Persistence**: In-Memory or SQLite (via SQLAlchemy or Pydantic)
- **Testing**: `pytest` and `httpx` (or FastAPI `TestClient`)

---

## 🚀 Step-by-Step Task Milestones

### Milestone 1: Inventory Management API
Implement REST endpoints to perform CRUD operations on store inventory items.

**Item Schema**:
- `sku` (string, unique, e.g. `"PROD-001"`)
- `name` (string)
- `category` (string)
- `price` (float, strictly > 0)
- `stock_quantity` (integer, strictly >= 0)

**Required Endpoints**:
- `POST /api/inventory`: Create a product. Reject negative prices or duplicate SKUs (return `400 Bad Request`).
- `GET /api/inventory`: List products with optional query parameter filtering by `category`, `min_price`, `max_price`, and pagination (`page`, `limit`).
- `GET /api/inventory/{sku}`: Retrieve single product details (return `404 Not Found` if missing).
- `PUT /api/inventory/{sku}`: Update price or stock quantity.
- `DELETE /api/inventory/{sku}`: Delete item from catalog.

---

### Milestone 2: Order Processing Engine & Business Logic
Implement order processing logic with stock validation rules.

**Order Rules**:
1. `POST /api/orders`: Place an order with customer details and list of requested items (`sku`, `quantity`).
2. **Stock Validation**:
   - Verify all requested SKUs exist and have sufficient `stock_quantity`.
   - Atomically decrement stock when order is successfully placed.
   - Reject order with an informative HTTP `400` error if stock is insufficient.
3. **Discount Rule**: Apply a **10% discount** on the total order price if the order subtotal exceeds **$150.00**.
4. `GET /api/orders/{order_id}`: Get order status (`PENDING`, `COMPLETED`, `CANCELLED`), item breakdown, discount applied, and final total.
5. `POST /api/orders/{order_id}/cancel`: Cancel order and restore item quantities back to inventory stock.

---

### Milestone 3: Batch Data Import & Analytics
1. **Batch CSV Import (`POST /api/inventory/import-csv`)**:
   - Upload/parse a CSV file containing product rows (sample structure in `data/sample_products.csv`).
   - Validate each row. Import valid rows; skip and record errors for invalid rows (e.g., negative prices, empty fields).
   - Return response summary: `{"imported": N, "failed": M, "errors": [{"row": 8, "reason": "Invalid price"}]}`.
2. **Analytics Summary (`GET /api/analytics/summary`)**:
   - Return aggregate metrics:
     - `total_inventory_value`: Sum of `(price * stock_quantity)` across catalog.
     - `top_categories`: Top 3 categories by total stock count.
     - `low_stock_alerts`: List of products with `stock_quantity < 5`.

---

### Milestone 4: Unit & Integration Testing
Write tests inside the `tests/` directory using `pytest`.

- **Unit Tests**:
  - Test inventory stock decrement & restoration logic.
  - Test the $150+ discount rule logic.
  - Test CSV validation function against valid and corrupt sample data.
- **Integration Tests**:
  - Test API endpoints using FastAPI `TestClient` or `httpx`.
  - Verify HTTP status codes (`200`, `201`, `400`, `404`, `422`).

Execute tests with:
```bash
pytest -v
```

---

### Milestone 5: 🌿 Git & Version Control Challenge (Mandatory)

We evaluate your Git workflow as closely as your Python code!

#### 1. Branching Strategy
- **Do not commit directly to `main`**.
- Create feature branches for each task milestone:
  - `feature/inventory-api`
  - `feature/order-processing`
  - `feature/csv-import-analytics`
  - `feature/unit-integration-tests`

#### 2. Commit Message Standards
Use semantic commit prefixes:
- `feat: add inventory CRUD endpoints`
- `fix: validate stock availability before order creation`
- `test: add unit tests for discount calculation`
- `docs: update setup instructions`



---

## 📥 Submission Instructions
1. Push your code and feature branches to a this GitHub repository.

