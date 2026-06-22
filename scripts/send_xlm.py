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