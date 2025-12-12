print("Program starting.")
print()
num1=int(input("Insert starting value: "))
num2=int(input("Insert stopping value: "))
print()
print("Starting for-loop:")
while num1<=num2:
    if num1==num2:
        print(num1)
    else:
        print(num1, end="")
    num1+=1
print()
print("Program ending.")    