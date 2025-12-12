import hashlib

storeFile = "credentials.txt"

def userPassword(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

def register(PUsername: str, PPassword: str) -> None:
    credentials = []
    with open(storeFile, 'a'): 
        pass
    with open(storeFile, 'r') as file:
        for line in file:
            id, username, password_hash = line.strip().split(';')
            credentials.append((int(id), username, password_hash))
    
    if credentials:
        creatid = max(id for id, _, _ in credentials) + 1
    else:
        creatid = 0
    
    password_hash = userPassword(PPassword)
    credentials.append((creatid, PUsername, password_hash))
    
    with open(storeFile, 'w') as file:
        for id, username, password_hash in credentials:
            file.write(f"{id};{username};{password_hash}\n")

def login(PUsername: str, PPassword: str) -> bool:
    with open(storeFile, 'r') as file:
        for line in file:
            id, username, password_hash = line.strip().split(';')
            if username == PUsername and password_hash == userPassword(PPassword):
                return True
    return False

def viewProfile(PUsername: str) -> list[str]:
    with open(storeFile, 'r') as file:
        for line in file:
            id, username, password_hash = line.strip().split(';')
            if username == PUsername:
                return [str(id), username]
    return []

def change_password(PUsername: str, PNewPassword: str) -> None:
    credentials = []
    with open(storeFile, 'r') as file:
        for line in file:
            id, username, password_hash = line.strip().split(';')
            credentials.append((int(id), username, password_hash))
    
    new_hash = userPassword(PNewPassword)
    
    for i, (id, username, password_hash) in enumerate(credentials):
        if username == PUsername:
            credentials[i] = (id, username, new_hash)
            break
    
    with open(storeFile, 'w') as file:
        for id, username, password_hash in credentials:
            file.write(f"{id};{username};{password_hash}\n")