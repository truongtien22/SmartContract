from stellar_sdk import Server, Keypair, Network, TransactionBuilder, Asset

class StellarService:
    @staticmethod
    def send_xlm_payment(secret_key: str, destination_wallet: str, amount: str):
        server = Server("https://horizon-testnet.stellar.org")
        source = Keypair.from_secret(secret_key)
        account = server.load_account(source.public_key)

        transaction = (
            TransactionBuilder(
                source_account=account,
                network_passphrase=Network.TESTNET_NETWORK_PASSPHRASE,
                base_fee=100
            )
            .append_payment_op(
                destination=destination_wallet,
                asset=Asset.native(),
                amount=str(amount)
            )
            .set_timeout(30)
            .build()
        )
        transaction.sign(source)
        response = server.submit_transaction(transaction)

        return {
            "tx_hash": response["hash"],
            "from_wallet": source.public_key,
            "to_wallet": destination_wallet,
            "amount": amount
        }