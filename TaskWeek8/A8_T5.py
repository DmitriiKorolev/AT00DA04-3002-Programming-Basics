import hashlib

storeFile = "credentials.txt"

def userPassword(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

def readTxt():
    credentials = []
    with open(storeFile, 'a'): 
        pass
    with open(storeFile, 'r') as file:
        for line in file:
            id, username, password_hash = line.strip().split(';')
            credentials.append((int(id), username, password_hash))
    return credentials

def writeTxt(credentials):
    with open(storeFile, 'w') as file:
        for id, username, password_hash in credentials:
            file.write(f"{id};{username};{password_hash}\n")

def register():
    username = input("Insert username: ")
    password = input("Insert password: ")
    
    credentials = readTxt()
    
    
    if credentials:
        creatid = max(id for id, _, _ in credentials) + 1
    else:
        creatid = 0
    
    password_hash = userPassword(password)
    credentials.append((creatid, username, password_hash))
    writeTxt(credentials)
    
    print("User registration completed!\n")

def login():
    username = input("Insert username: ")
    password = input("Insert password: ")
    
    credentials = readTxt()
    password_hash = userPassword(password)
    
    for id, stored_username, stored_hash in credentials:
        if stored_username == username and stored_hash == password_hash:
            print("Authentication successful!\n")
            user_menu(id, username)
            return
    
    print("Authentication failed!\n")

def user_menu(id, username):
    while True:
        print("User menu:")
        print("1 - View profile")
        print("2 - Change password")
        print("0 - Logout")
        
        choice = input("Your choice: ")
        
        if choice == "0":
            print("Logging out...\n")
            break
        elif choice == "1":
            print(f"Profile ID {id} - {username}\n")

def main():
    print("Program starting.")
    
    while True:
        print("Options:")
        print("1 - Login")
        print("2 - Register")
        print("0 - Exit")
        
        choice = input("Your choice: ")
        
        if choice == "0":
            print("Exiting program.\n")
            break
        elif choice == "1":
            login()
        elif choice == "2":
            register()
    
    print("Program ending.")

if __name__ == "__main__":
    main()