from stellar_sdk import (
    Server,
    Keypair,
    Network,
    TransactionBuilder,
    Asset,
)

source_secret = "SCB3AXHDQIGZPGLXT5PT7FMPMXXDBUBOHVQUBIO4OS3FLNRVLFDFGMK4"
destination = "GAYSM32TBS6I2VPAFC6M7POO4EYW6Q4PCHDK3J3GVM4ZHBOMD4IOV6V6"

server = Server("https://horizon-testnet.stellar.org")

source_keypair = Keypair.from_secret(source_secret)

source_account = server.load_account(source_keypair.public_key)

transaction = (
    TransactionBuilder(
        source_account=source_account,
        network_passphrase=Network.TESTNET_NETWORK_PASSPHRASE,
        base_fee=100,
    )
    .append_payment_op(
    destination=destination,
    amount="10",
    asset=Asset.native()
)
    .set_timeout(30)
    .build()
)

transaction.sign(source_keypair)

response = server.submit_transaction(transaction)
print("Transaction Hash:", response["hash"])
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
            amount=amount
        )
        .build()
    )
    transaction.sign(source)
    response = server.submit_transaction(transaction)
    return response["hash"]
