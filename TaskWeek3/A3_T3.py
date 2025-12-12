print("Program starting.\nThis is a program with simple menu, where you can choose which operation the program performs.")
greeting=input("Before the menu, please insert your name: ")
print("\nOptions:\n1 - Print welcome message\n0 - Exit")
choise=int(input("Your choice: "))
if choise==1:
    print(f"Welcome {greeting}")
elif choise==0:
    print("Exiting...")
else:
    print("Unknown option.")
print("\nProgram ending.")