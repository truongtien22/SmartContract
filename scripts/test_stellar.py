from stellar_sdk import Keypair

kp = Keypair.random()

print("Public:", kp.public_key)
print("Secret:", kp.secret)