import os
import razorpay
from datetime import datetime
from sqlalchemy.orm import Session
from .models import Order, Payment

def get_client():
    key = os.getenv("RAZORPAY_KEY_ID")
    secret = os.getenv("RAZORPAY_KEY_SECRET")
    if not key or not secret:
        return None
    return razorpay.Client(auth=(key, secret))

def sync_from_razorpay(db: Session):
    client = get_client()
    if not client:
        return {"status": "demo", "message": "No Razorpay keys — using seeded demo data"}

    # Fetch recent payments (last 100)
    try:
        payments = client.payment.all({"count": 100})
    except Exception as e:
        return {"status": "error", "message": str(e)}

    synced = 0
    for p in payments.get("items", []):
        existing = db.query(Payment).filter(Payment.payment_id == p["id"]).first()
        if not existing:
            payment = Payment(
                payment_id=p["id"],
                order_id=p.get("order_id", ""),
                amount=p.get("amount", 0) / 100.0,
                status=p.get("status", ""),
                method=p.get("method", ""),
            )
            db.add(payment)
            synced += 1

        # Ensure order exists
        oid = p.get("order_id")
        if oid:
            order = db.query(Order).filter(Order.order_id == oid).first()
            if not order:
                order = Order(order_id=oid, amount=p.get("amount", 0) / 100.0, status="synced")
                db.add(order)

    db.commit()
    return {"status": "synced", "new_payments": synced}
