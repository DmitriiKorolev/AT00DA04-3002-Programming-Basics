import hashlib

# Constants
CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"


def hash_password(password: str) -> str:
    """
    Hash the password using MD5 and return the hex digest.
    """
    # TODO: Implement password hashing
    pass


def register(PUsername: str, PPassword: str) -> None:
    """
    Register a new user by appending their credentials to the file.
    """
    # TODO: Count existing users to assign a new ID
    # TODO: Hash the password
    # TODO: Write the new user to the file
    pass


def login(PUsername: str, PPassword: str) -> bool:
    """
    Check if the username and password match an entry in the credentials file.
    """
    # TODO: Hash the input password
    # TODO: Read the file and compare credentials
    pass


def viewProfile(PUsername: str) -> list[str]:
    """
    Return the user ID and username for the given username.
    """
    # TODO: Read the file and return the matching profile
    pass


def change_password(PUsername: str, PNewPassword: str) -> None:
    """
    Change the password for the given username.
    """
    # TODO: Read all lines, update the password for the matching user
    # TODO: Write the updated lines back to the file
    pass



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

        # TODO: Handle menu choices
        # - If login: ask for username and password, call login()
        # - If register: ask for username and password, call register()
        # - If exit: break the loop
        pass

def userMenu(PUsername: str) -> None:
    while True:
        showUserMenu()
        choice = askChoice()

        # TODO: Handle user menu choices
        # - View profile
        # - Change password
        # - Logout
        pass

def askChoice() -> int:
    return int(input("Your choice: "))

def askValue(PPrompt: str) -> str:
    return input(f"Insert {PPrompt}: ")

if __name__ == "__main__":
    main()