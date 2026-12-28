from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from sqlalchemy.sql import func
from .database import Base

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(String, unique=True, index=True)
    amount = Column(Float)
    status = Column(String)
    created_at = Column(DateTime, server_default=func.now())

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    payment_id = Column(String, unique=True, index=True)
    order_id = Column(String, index=True)
    amount = Column(Float)
    status = Column(String)
    method = Column(String)
    created_at = Column(DateTime, server_default=func.now())

class Reconciliation(Base):
    __tablename__ = "reconciliations"
    id = Column(Integer, primary_key=True, index=True)
    target_date = Column(String)
    run_date = Column(DateTime, server_default=func.now())
    matched = Column(Integer, default=0)
    mismatches = Column(Integer, default=0)
    amount_diff = Column(Float, default=0.0)
    summary = Column(Text)
    excel_path = Column(String)
    email_sent = Column(Boolean, default=False)
