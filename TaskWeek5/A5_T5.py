print("Program starting.")
def printing():
    
    print("Options:")
    print("1 - Insert word")
    print("2 - Show current word")
    print("3 - Show current word in reverse")
    print("0 - Exit")
    
    return None


def choice():
    word=""
    while True:
        f=printing()
        a=int(input("Your choice: "))
        if a ==1:
            word=input("Insert word: ")
            print()
        elif a==2:
            print(f"Current word - \"{word}\"")
            print()
        elif a==3:
            print(f"Word reversed - \"{word[::-1]}\"")
            print()
        elif a==0:
            print("Exiting program.")
            print()
            print("Program ending.")
            break
        else:
            print("Unknown option! try again.")
            continue
            
choice()

