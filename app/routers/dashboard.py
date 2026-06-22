from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.invoice import Invoice
from app.models.payment import Payment

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

@router.get("")
def get_dashboard(db: Session = Depends(get_db)):

    total_invoices = db.query(Invoice).count()

    paid_invoices = db.query(Invoice).filter(
        Invoice.status == "PAID"
    ).count()

    total_transactions = db.query(Payment).count()

    revenue = db.query(
        func.coalesce(func.sum(Payment.amount), 0)
    ).scalar()

    return {
        "total_invoices": total_invoices,
        "paid_invoices": paid_invoices,
        "total_transactions": total_transactions,
        "revenue": float(revenue)
    }