import os
from cryptography.fernet import Fernet

files = []

for file in os.listdir():
    if file in ('Ransomware.py', 'key.key', 'decrypter.py'):
        continue
    if file.endswith('.encrypted') and os.path.isfile(file):
        files.append(file)

with open("key.key", "rb") as key_file:
    secretkey = key_file.read()

fernet = Fernet(secretkey)

for file in files:
    try:
        with open(file, "rb") as encrypted_file:
            encrypted_content = encrypted_file.read()
        decrypted_content = fernet.decrypt(encrypted_content)
        original_filename = file[:-10]
        with open(original_filename, "wb") as decrypted_file:
            decrypted_file.write(decrypted_content)
        os.remove(file)
        print(f"Decrypted and restored: {original_filename}")
    except Exception as e:
        print(f"Failed to decrypt {file}: {e}")

print("Decryption complete.")

    
    
    