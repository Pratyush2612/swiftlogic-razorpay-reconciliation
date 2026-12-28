import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import math
import os
from .models import Order, Payment, Reconciliation

def clean_nan(obj):
    if isinstance(obj, float) and (math.isnan(obj) or math.isinf(obj)):
        return None
    if isinstance(obj, dict):
        return {k: clean_nan(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [clean_nan(i) for i in obj]
    return obj

def reconcile(db: Session, target_date: str = None):
    if not target_date:
        target_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    orders = db.query(Order).all()
    payments = db.query(Payment).all()

    order_map = {o.order_id: o for o in orders}
    payment_map = {p.order_id: p for p in payments if p.order_id}

    matched = 0
    mismatches = 0
    amount_diff = 0.0
    rows = []

    for oid, order in order_map.items():
        pay = payment_map.get(oid)
        if pay and abs((pay.amount or 0) - (order.amount or 0)) < 0.01 and pay.status == "captured":
            matched += 1
            status = "matched"
        else:
            mismatches += 1
            status = "mismatch"
            if pay:
                amount_diff += abs((pay.amount or 0) - (order.amount or 0))
            else:
                amount_diff += order.amount or 0

        rows.append({
            "order_id": oid,
            "order_amount": order.amount,
            "payment_id": pay.payment_id if pay else None,
            "payment_amount": pay.amount if pay else None,
            "status": status,
            "diff": (pay.amount or 0) - (order.amount or 0) if pay else -(order.amount or 0),
        })

    # Unmatched payments
    for pid, pay in payment_map.items():
        if pid not in order_map:
            mismatches += 1
            amount_diff += pay.amount or 0
            rows.append({
                "order_id": pid,
                "order_amount": None,
                "payment_id": pay.payment_id,
                "payment_amount": pay.amount,
                "status": "payment_only",
                "diff": pay.amount or 0,
            })

    summary = f"Matched: {matched}, Mismatches: {mismatches}, Amount diff: ₹{amount_diff:.2f}"

    # Excel
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)
    excel_path = str(reports_dir / f"recon_{target_date}_{datetime.now().strftime('%H%M%S')}.xlsx")

    wb = Workbook()
    ws = wb.active
    ws.title = "Reconciliation"
    headers = ["Order ID", "Order Amount", "Payment ID", "Payment Amount", "Status", "Diff"]
    ws.append(headers)
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor="DDEBF7")

    for r in rows:
        ws.append([r["order_id"], r["order_amount"], r["payment_id"], r["payment_amount"], r["status"], r["diff"]])

    red_fill = PatternFill("solid", fgColor="FFC7CE")
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        if row[4].value != "matched":
            for cell in row:
                cell.fill = red_fill

    wb.save(excel_path)

    recon = Reconciliation(
        target_date=target_date,
        matched=matched,
        mismatches=mismatches,
        amount_diff=amount_diff,
        summary=summary,
        excel_path=excel_path,
    )
    db.add(recon)
    db.commit()
    db.refresh(recon)

    return clean_nan({
        "recon_id": recon.id,
        "matched": matched,
        "mismatches": mismatches,
        "amount_diff": amount_diff,
        "summary": summary,
        "excel_path": excel_path,
    })
