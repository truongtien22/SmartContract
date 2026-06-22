from stellar_sdk import Server

server = Server("https://horizon-testnet.stellar.org")

account = server.accounts().account_id(
    "GBAUQZDFH574ETGSQ6G6SKKEPSCSIG5QDVBTZRGUCZJ5TH555SAQQH6K"
).call()

print(account["balances"])