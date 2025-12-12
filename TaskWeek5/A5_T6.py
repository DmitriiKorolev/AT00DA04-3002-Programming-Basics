print("Program starting.")
def showOptions():
    print("Options:")
    print("1 - Show count")
    print("2 - Increase count")
    print("3 - Reset count")
    print("0 - Exit")
    return None
  
def askChoice():
    userchoice=input("Your choice: ")
    if userchoice.isnumeric():
        return int(userchoice)
    else:
        return -1
def main():
    count=0
    while True:
        showOptions()
        choice=askChoice()
        
        if choice==1:
            print(f"Current count - {count}")
            print()

        elif choice==2:
            count+=1
            print("Count increased!")
            print()

        elif choice==3:
            count=0
            print("Cleared count!")
            print()

        elif choice==0:
            print("Exiting program.")
            print()
            print("Program ending.")
            break
        else:
            print("Unknown option!")
            print()
            
        
main()
