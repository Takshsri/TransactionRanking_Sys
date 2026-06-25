# Transaction Ranking System

## Overview

This project is a backend service built using **FastAPI** and **PostgreSQL** with a simple frontend using **Jinja2 Templates**. The system processes transactions, maintains user statistics, and generates a leaderboard based on a calculated ranking score.

---

## Features

* Create and process transactions
* User summary API
* Ranking leaderboard API
* Duplicate transaction prevention
* Request validation using Pydantic
* Ranking based on multiple factors
* Simple web interface using Jinja2

---

# How to Run the Project

## 1. Clone the Repository

```bash
git clone <repository-url>
cd BackendAssignment
```

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Configure Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/transaction_db
BASE_URL=http://127.0.0.1:8000
```

## 5. Start the Application

```bash
uvicorn app.main:app --reload
```

Application:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# API Documentation

## POST /transaction

Processes a new transaction.

### Request

```json
{
  "transaction_id": "TXN001",
  "user_id": "user1",
  "amount": 1000
}
```

### Response

```json
{
  "message": "Transaction recorded successfully",
  "user_id": "user1",
  "total_amount": 1000,
  "transaction_count": 1,
  "score": 730
}
```

---

## GET /summary/{user_id}

Returns transaction statistics for a specific user.

### Example

```http
GET /summary/user1
```

### Response

```json
{
  "user_id": "user1",
  "total_amount": 1000,
  "transaction_count": 1,
  "average_amount": 1000,
  "score": 730
}
```

---

## GET /ranking

Returns users ordered by ranking score.

### Example

```http
GET /ranking?limit=10
```

### Response

```json
[
  {
    "rank": 1,
    "user_id": "user1",
    "total_amount": 12000,
    "transaction_count": 4,
    "score": 8520
  }
]
```

---

# Ranking Calculation

The ranking score is calculated using multiple factors:

```text
Score = (Total Amount × 0.7) + (Transaction Count × 30)
```

This approach rewards both:

* Higher transaction values
* Consistent transaction activity

Using more than one factor helps prevent rankings from being determined solely by a single large transaction.

---
## Ranking Optimization

The leaderboard uses PostgreSQL's **`DENSE_RANK()` window function** to calculate rankings directly in the database instead of assigning ranks in application code.

### Why `DENSE_RANK()`?

* Ranking is computed by the database, reducing application-side processing.
* Users with the same score receive the same rank.
* Consecutive ranks are maintained without gaps.
* The implementation scales efficiently for larger datasets compared to manually iterating through all users in Python.

Example:

| User    | Score | Rank |
| ------- | ----: | ---: |
| Alice   |   950 |    1 |
| Bob     |   950 |    1 |
| Charlie |   900 |    2 |

The implementation uses:

```python
func.dense_rank()
    .over(order_by=User.score.desc())
    .label("rank")
```

This approach leverages PostgreSQL's optimized window functions, making leaderboard generation faster, cleaner, and more scalable.


# Duplicate Request Prevention

Duplicate transactions are prevented using a unique constraint on the transaction identifier.

```python
transaction_id = Column(
    String(50),
    unique=True,
    nullable=False
)
```

If the same transaction is submitted more than once:

* The database rejects the duplicate insert.
* An HTTP 409 Conflict response is returned.

This guarantees that the same transaction cannot be processed multiple times.

---

# Concurrency Handling

The application uses database row-level locking:

```python
.with_for_update()
```

This ensures that simultaneous updates to the same user are processed safely and prevents inconsistent balances or scores.

---
## Performance Considerations

* **Indexed lookups:** `user_id` and `transaction_id` are indexed through unique constraints for fast retrieval.
* **Duplicate prevention:** Database-level unique constraint on `transaction_id` ensures idempotent transaction processing.
* **Row-level locking:** `SELECT ... FOR UPDATE` (`with_for_update()`) prevents inconsistent updates during concurrent transactions.
* **Database ranking:** `DENSE_RANK()` computes leaderboard rankings efficiently inside PostgreSQL.
* **Result limiting:** The `/ranking` endpoint supports a `limit` query parameter to return only the top *N* users, reducing response size for large datasets.


# Tech Stack

## Backend

* FastAPI
* SQLAlchemy
* PostgreSQL
* Pydantic

## Frontend

* Jinja2 Templates
* HTML
* JavaScript

## Deployment

* Backend: Render
* Database: PostgreSQL
