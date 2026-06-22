from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.invoice import Invoice
from app.schemas.invoice_schema import InvoiceCreate
from app.services.invoice_service import InvoiceService

router = APIRouter(prefix="/invoices", tags=["SmartPay Invoices"])

@router.post("")
def create_smartpay_invoice(invoice_data: InvoiceCreate = Body(...), db: Session = Depends(get_db)):
    merchant = db.query(User).filter(User.id == invoice_data.merchant_id).first()
    if not merchant:
        raise HTTPException(status_code=404, detail="Không tìm thấy thông tin Merchant")

    new_invoice = Invoice(
        amount=invoice_data.amount,
        asset=invoice_data.asset,
        description=invoice_data.description,
        merchant_id=invoice_data.merchant_id,
        status="PENDING"
    )
    db.add(new_invoice)
    db.commit()
    db.refresh(new_invoice)

    # Gọi Service xử lý sinh ảnh mã QR mã hóa Base64
    qr_base64_str = InvoiceService.generate_qr_base64(new_invoice.id)

    return {
        "message": "Tạo hóa đơn thành công!",
        "invoice_id": new_invoice.id,
        "amount": new_invoice.amount,
        "status": new_invoice.status,
        "qr_code_base64": f"data:image/png;base64,{qr_base64_str}"
    }

@router.get("/{invoice_id}")
def get_invoice_details(invoice_id: int, db: Session = Depends(get_db)):
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Hóa đơn không tồn tại")
    return {
        "invoice_id": invoice.id,
        "amount_requested": invoice.amount,
        "asset": invoice.asset,
        "description": invoice.description,
        "status": invoice.status,
        "merchant_id": invoice.merchant_id
    }
