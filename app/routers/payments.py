from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.invoice import Invoice
from app.schemas.invoice_schema import CompletePayRequest
from app.services.stellar_service import StellarService

router = APIRouter(tags=["SmartPay Core Payments"])

@router.post("/invoices/{invoice_id}/pay")
def pay_invoice(invoice_id: int, data: CompletePayRequest, db: Session = Depends(get_db)):
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Hóa đơn không tồn tại")
    if invoice.status == "PAID":
        return {"message": "Hóa đơn này đã được thanh toán rồi!", "invoice_id": invoice.id}

    try:
        merchant_wallet = "GAYSM32TBS6I2VPAFC6M7POO4EYW6Q4PCHDK3J3GVM4ZHBOMD4IOV6V6"

        # Gọi StellarService xử lý lệnh thanh toán Auto-Swap On-chain cực xịn
        tx_hash = StellarService.execute_path_payment_swap(
            secret_key=data.sender_secret,
            destination_wallet=merchant_wallet,
            usdc_amount=invoice.amount,
            xlm_max_pay=data.xlm_amount_pay
        )

        invoice.status = "PAID"
        invoice.tx_hash = tx_hash
        db.commit()

        return {
            "message": "Thanh toán Auto-Swap XLM -> USDC thành công hoàn tất!",
            "invoice_id": invoice.id,
            "status": "PAID",
            "tx_hash": tx_hash,
            "explorer_url": f"https://stellar.expert{tx_hash}"
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Giao dịch Auto-Swap thất bại: {str(e)}")
