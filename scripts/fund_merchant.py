import requests

public_key = "GAYSM32TBS6I2VPAFC6M7POO4EYW6Q4PCHDK3J3GVM4ZHBOMD4IOV6V6"

url = f"https://friendbot.stellar.org/?addr={public_key}"

r = requests.get(url)

print(r.status_code)
print(r.text)