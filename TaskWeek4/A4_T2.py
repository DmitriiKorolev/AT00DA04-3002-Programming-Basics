print("Program starting.")
print()
num1=int(input("Insert starting value: "))
num2=int(input("Insert stopping value: "))
print()
print("Starting for-loop:")
for i in range(num1,num2+1):
    if i==num2:
        print(i)
    else:
        print(i, end="")    
   
print()
print("Program ending.")    