from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import Dict, List
from uuid import uuid4


TWOPLACES = Decimal("0.01")


def as_money(amount: Decimal | float | str) -> Decimal:
    return Decimal(str(amount)).quantize(TWOPLACES, rounding=ROUND_HALF_UP)


@dataclass
class Invoice:
    customer_id: str
    description: str
    amount: Decimal
    currency: str = "USD"
    id: str = field(default_factory=lambda: str(uuid4()))
    status: str = "unpaid"
    issued_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    paid_at: str | None = None

    def to_dict(self) -> Dict[str, str]:
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "description": self.description,
            "amount": f"{self.amount:.2f}",
            "currency": self.currency,
            "status": self.status,
            "issued_at": self.issued_at,
            "paid_at": self.paid_at,
        }


class BillingService:
    def __init__(self) -> None:
        self._invoices: Dict[str, Invoice] = {}

    def create_invoice(
        self,
        customer_id: str,
        description: str,
        amount: Decimal | float | str,
        currency: str = "USD",
    ) -> Invoice:
        invoice = Invoice(
            customer_id=customer_id,
            description=description,
            amount=as_money(amount),
            currency=currency,
        )
        self._invoices[invoice.id] = invoice
        return invoice

    def list_invoices(self, customer_id: str | None = None) -> List[Invoice]:
        invoices = list(self._invoices.values())
        if customer_id:
            invoices = [i for i in invoices if i.customer_id == customer_id]
        return sorted(invoices, key=lambda i: i.issued_at)

    def mark_paid(self, invoice_id: str) -> Invoice:
        invoice = self.get_invoice(invoice_id)
        invoice.status = "paid"
        invoice.paid_at = datetime.utcnow().isoformat()
        return invoice

    def get_invoice(self, invoice_id: str) -> Invoice:
        if invoice_id not in self._invoices:
            raise KeyError(f"Invoice {invoice_id} was not found")
        return self._invoices[invoice_id]

    def totals(self) -> Dict[str, str]:
        total_issued = as_money(sum(i.amount for i in self._invoices.values()))
        total_paid = as_money(sum(i.amount for i in self._invoices.values() if i.status == "paid"))
        outstanding = as_money(total_issued - total_paid)
        return {
            "issued": f"{total_issued:.2f}",
            "paid": f"{total_paid:.2f}",
            "outstanding": f"{outstanding:.2f}",
        }
