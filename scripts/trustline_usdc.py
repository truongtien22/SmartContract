from stellar_sdk import Server, Keypair, TransactionBuilder, Network, Asset

server = Server("https://horizon-testnet.stellar.org")

merchant = Keypair.from_secret("SAVYGNGSEQY32YKLL73AMZHPJQXVSZS74F2WJKGDJQNMWB7MYGY3W4CV")

usdc_test = Asset("USDC_TEST", "G...ISSUER_PUBLIC_KEY...")

account = server.load_account(merchant.public_key)

transaction = (
    TransactionBuilder(
        source_account=account,
        network_passphrase=Network.TESTNET_NETWORK_PASSPHRASE,
        base_fee=100
    )
    .append_change_trust_op(asset=usdc_test)
    .build()
)

transaction.sign(merchant)
response = server.submit_transaction(transaction)
print(response)

