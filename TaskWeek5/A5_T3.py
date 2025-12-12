def main():
    print("Program starting.")
    name=askName()
    greetUser(name)
    print("Program ending.")
    return None
def askName():
    userName=input("Insert name: ")
    return userName
def greetUser(PName):
    print(f"Hello {PName}!")
    return None
main()