from app.database import SessionLocal, engine, Base
from app.models import Order, Payment
from datetime import datetime, timedelta
import random

Base.metadata.create_all(bind=engine)
db = SessionLocal()

# Clear existing demo data
db.query(Order).delete()
db.query(Payment).delete()
db.commit()

statuses = ["paid", "created", "attempted"]
methods = ["card", "upi", "netbanking", "wallet"]

for i in range(20):
    order_id = f"order_{1000 + i}"
    amount = round(random.uniform(500, 15000), 2)
    status = random.choice(statuses)
    order = Order(order_id=order_id, amount=amount, status=status)
    db.add(order)

    if status == "paid" or random.random() > 0.3:
        payment_id = f"pay_{2000 + i}"
        pay_status = "captured" if status == "paid" else random.choice(["captured", "failed", "authorized"])
        payment = Payment(
            payment_id=payment_id,
            order_id=order_id,
            amount=amount if pay_status == "captured" else amount * random.uniform(0.8, 1.2),
            status=pay_status,
            method=random.choice(methods),
        )
        db.add(payment)

db.commit()
db.close()
print("Demo data seeded: 20 orders + payments")
