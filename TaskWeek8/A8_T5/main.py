from loginLib import login, register, viewProfile, change_password

def main() -> None:
    print("Program starting.")
    mainMenu()
    print("Program ending.")

def showOptions() -> None:
    print("Options:")
    print("1 - Login")
    print("2 - Register")
    print("0 - Exit")

def showUserMenu() -> None:
    print("User menu:")
    print("1 - View profile")
    print("2 - Change password")
    print("0 - Logout")

def mainMenu() -> None:
    while True:
        showOptions()
        choice = askChoice()

        if choice == 1:
            username = input("Insert username: ")
            password = input("Insert password: ")
            if login(username, password):
                print("Authentication successful!\n")
                userMenu(username)
            else:
                print("Authentication failed!\n")
        elif choice == 2:
            username = input("Insert username: ")
            password = input("Insert password: ")
            register(username, password)
            print("User registration completed!\n")
        elif choice == 0:
            break

def userMenu(username: str) -> None:
    while True:
        showUserMenu()
        choice = askChoice()

        if choice == 1:
            profile = viewProfile(username)
            print(f"Profile ID {profile[0]} - {profile[1]}\n")
        elif choice == 2:
            change_password(username, "")
        elif choice == 0:
            print("Logging out...\n")
            break

def askChoice() -> int:
    return int(input("Your choice: "))

if __name__ == "__main__":
    main()