print("Program starting.\nThis is a program with simple menu, where you can choose which operation the program performs.")
greeting=input("Before the menu, please insert your name: ")

print("Options:")
print("1 - Print welcome message")
print("2 - Print the name backwards")
print("3 - Print the first character")
print("4 - Show the amount of characters in the name")
print("O - Exit")

choise=int(input("Your choice: "))
if choise==1:
    print("Welcome John")
elif choise==2:
    print(f"Your name backwards is {greeting[::-1]}")
elif choise==3:
    print(f"The first character in name \"{greeting}\" is \"{greeting[0]}\"")
elif choise==4:
    print(f"There are {len(greeting)} characters in the name \"{greeting}\"")
elif choise==0:
    print("Exiting...")
else:
    print("Unknown option.")
print("\nProgram ending.")