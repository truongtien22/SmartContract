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

        # Gọi StellarService gửi XLM trực tiếp
        payment_result = StellarService.send_xlm_payment(
            secret_key=data.sender_secret,
            destination_wallet=merchant_wallet,
            amount=data.xlm_amount_pay
        )

        tx_hash = payment_result["tx_hash"]
        invoice.status = "PAID"
        invoice.tx_hash = tx_hash
        from app.models.payment import Payment

        payment = Payment(
            invoice_id=invoice.id,
            from_wallet=payment_result["from_wallet"],
            to_wallet=payment_result["to_wallet"],
            amount=payment_result["amount"],
            tx_hash=tx_hash,
            status="SUCCESS"
        )

        db.add(payment)
        db.commit()

        return {
            "message": "Thanh toán XLM -> XLM thành công!",
            "invoice_id": invoice.id,
            "status": "PAID",
            "tx_hash": tx_hash,
            "explorer_url": f"https://stellar.expert/explorer/testnet/tx/{tx_hash}"
        }

    except Exception as e:
        print("Error detail:", e)  # log chi tiết lỗi ra console
        raise HTTPException(status_code=400, detail=f"Giao dịch XLM thất bại: {str(e)}")
