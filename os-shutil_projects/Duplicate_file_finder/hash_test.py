import hashlib


def hashing(path):  # function to return the hashed version of file in hexadecimal
    with open(path, "rb") as file:
        content = file.read()
        hashed = hashlib.sha256(content).hexdigest()
        return hashed
