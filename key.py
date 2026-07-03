from cryptography.fernet import Fernet

# Generate a key (run ONCE)
key = Fernet.generate_key()
print(key.decode())