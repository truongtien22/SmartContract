import qrcode
import io
import base64

class InvoiceService:
    @staticmethod
    def generate_qr_base64(invoice_id: int) -> str:
        invoice_payload = f"smartpay:invoice:{invoice_id}"
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(invoice_payload)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode('utf-8')
