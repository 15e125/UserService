from billing_app.service import BillingService


def test_create_and_get_invoice():
    service = BillingService()

    invoice = service.create_invoice(
        customer_id="cust-1",
        description="Monthly subscription",
        amount="19.99",
    )

    found = service.get_invoice(invoice.id)
    assert found.id == invoice.id
    assert found.amount == invoice.amount
    assert found.status == "unpaid"


def test_mark_invoice_paid_changes_status_and_totals():
    service = BillingService()

    invoice = service.create_invoice("cust-1", "Subscription", "20.00")
    service.create_invoice("cust-2", "Setup fee", "30.00")

    service.mark_paid(invoice.id)

    totals = service.totals()
    assert totals == {"issued": "50.00", "paid": "20.00", "outstanding": "30.00"}


def test_filter_invoices_by_customer():
    service = BillingService()
    service.create_invoice("cust-1", "Subscription", "10")
    service.create_invoice("cust-2", "Implementation", "100")

    filtered = service.list_invoices(customer_id="cust-2")

    assert len(filtered) == 1
    assert filtered[0].customer_id == "cust-2"
