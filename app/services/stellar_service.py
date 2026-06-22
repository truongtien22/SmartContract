from stellar_sdk import Server, Keypair, Network, TransactionBuilder, Asset


class StellarService:
    @staticmethod
    def execute_path_payment_swap(secret_key: str, destination_wallet: str, usdc_amount: float, xlm_max_pay: float):
        # 1. Kết nối On-chain tới mạng thử nghiệm Testnet
        server = Server("https://stellar.org")
        source_keypair = Keypair.from_secret(secret_key)
        source_account = server.load_account(source_keypair.public_key)

        # 2. XÂY DỰNG GIAO DỊCH: Chuyển thẳng XLM trực tiếp từ người mua sang người bán
        transaction = (
            TransactionBuilder(
                source_account=source_account,
                network_passphrase=Network.TESTNET_NETWORK_PASSPHRASE,
                base_fee=server.fetch_base_fee(),
            )
            # Thay thế lệnh append_path_payment cũ bằng lệnh append_payment_op để bắn XLM trực tiếp
            .append_payment_op(
                destination=destination_wallet,
                asset=Asset.native(),  # Chuyển đồng tiền gốc XLM cực mượt
                amount=str(usdc_amount),  # Số lượng XLM chuyển đi bằng đúng số tiền hóa đơn yêu cầu
            )
            .set_timeout(30)
            .build()
        )

        # 3. Ký số bảo mật và gửi lên Blockchain
        transaction.sign(source_keypair)
        response = server.submit_transaction(transaction)
        return response.get("hash")
