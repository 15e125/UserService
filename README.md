# UserService Billing App

A lightweight billing application with a REST API for invoice creation, payment tracking, and balance totals.

## Features
- Create invoices for customers.
- List and retrieve invoices.
- Mark invoices as paid.
- View aggregate issued, paid, and outstanding totals.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

API runs on `http://localhost:8000`.

## API endpoints
- `GET /health`
- `POST /invoices`
- `GET /invoices`
- `GET /invoices/<invoice_id>`
- `POST /invoices/<invoice_id>/pay`
- `GET /totals`

### Example create invoice request
```bash
curl -X POST http://localhost:8000/invoices \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cust-001",
    "description": "SaaS Pro Plan",
    "amount": "49.99",
    "currency": "USD"
  }'
```

## Tests
```bash
pytest -q
```
