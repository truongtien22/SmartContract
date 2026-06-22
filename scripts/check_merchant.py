from stellar_sdk import Server

server = Server("https://horizon-testnet.stellar.org")

account = server.accounts().account_id(
    "GAYSM32TBS6I2VPAFC6M7POO4EYW6Q4PCHDK3J3GVM4ZHBOMD4IOV6V6"
).call()

print(account["balances"])