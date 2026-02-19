from __future__ import annotations

from flask import Flask, jsonify, request

from billing_app.service import BillingService


def create_app() -> Flask:
    app = Flask(__name__)
    billing = BillingService()

    @app.get("/health")
    def health() -> tuple[dict[str, str], int]:
        return {"status": "ok"}, 200

    @app.post("/invoices")
    def create_invoice() -> tuple[dict, int]:
        payload = request.get_json(silent=True) or {}
        required = ["customer_id", "description", "amount"]
        missing = [field for field in required if field not in payload]
        if missing:
            return {"error": f"Missing required fields: {', '.join(missing)}"}, 400

        invoice = billing.create_invoice(
            customer_id=payload["customer_id"],
            description=payload["description"],
            amount=payload["amount"],
            currency=payload.get("currency", "USD"),
        )
        return invoice.to_dict(), 201

    @app.get("/invoices")
    def list_invoices() -> tuple[dict, int]:
        customer_id = request.args.get("customer_id")
        invoices = [invoice.to_dict() for invoice in billing.list_invoices(customer_id)]
        return {"items": invoices, "count": len(invoices)}, 200

    @app.get("/invoices/<invoice_id>")
    def get_invoice(invoice_id: str) -> tuple[dict, int]:
        try:
            invoice = billing.get_invoice(invoice_id)
        except KeyError as exc:
            return {"error": str(exc)}, 404
        return invoice.to_dict(), 200

    @app.post("/invoices/<invoice_id>/pay")
    def pay_invoice(invoice_id: str) -> tuple[dict, int]:
        try:
            invoice = billing.mark_paid(invoice_id)
        except KeyError as exc:
            return {"error": str(exc)}, 404
        return invoice.to_dict(), 200

    @app.get("/totals")
    def totals() -> tuple[dict, int]:
        return jsonify(billing.totals()), 200

    return app
