# gfi.py
from stellar_sdk import Server, Keypair, TransactionBuilder, Network, Asset

server = Server("https://horizon-testnet.stellar.org")

# Ví nguồn (khách)
source = Keypair.from_secret("SCB3AXHDQIGZPGLXT5PT7FMPMXXDBUBOHVQUBIO4OS3FLNRVLFDFGMK4")
# Ví đích (merchant)
destination = "GAYSM32TBS6I2VPAFC6M7POO4EYW6Q4PCHDK3J3GVM4ZHBOMD4IOV6V6"

# Asset USDC trên Testnet (thay bằng issuer thật trên Testnet)
usdc = Asset("USDC", "G...ISSUER_PUBLIC_KEY...")

account = server.load_account(source.public_key)

transaction = (
    TransactionBuilder(
        source_account=account,
        network_passphrase=Network.TESTNET_NETWORK_PASSPHRASE,
        base_fee=100
    )
    .append_path_payment_strict_send_op(
        destination=destination,
        send_asset=Asset.native(),   # XLM
        send_amount="10",            # số XLM gửi
        dest_asset=usdc,             # USDC
        dest_min="9",                # số USDC tối thiểu nhận
        path=[]
    )
    .build()
)

transaction.sign(source)
response = server.submit_transaction(transaction)
print(response)
