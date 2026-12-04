import hashlib

def get_hash(file_path):
    with open(file_path,"rb") as file:
        data=file.read()
        return hashlib.sha256(data).hexdigest()

print(get_hash("test.txt"))