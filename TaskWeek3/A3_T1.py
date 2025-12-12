print("Program starting.\nInsert two integers.")
num1=int(input("Insert first integers: "))
num2=int(input("Insert second integers: "))
print("Comparing inserted integers.")
if num1>num2:
    print("First integer is greater.")
elif num1<num2:
    print("Second integer is greater.")
else:
    print("integers are the same")
print(f"\nAdding integers together\n{num1} + {num2} = {num1+num2}", end="\n\n")
print("Checking the parity of the sum...")
sum=num1+num2
if sum%2==0:
    print("Sum is even.")
else:
    print("Sum is odd.")
print("Program ending.")