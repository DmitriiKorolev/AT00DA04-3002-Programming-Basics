print("Program starting.")
print()
print("Check multiplicative persistence.")
num = int(input("Insert an integer: "))
step=0

while num>=10:
    coast=1
    numlist=[]
    
    for i in str(num):
        numlist.append(i)
    
    
    for i in str(num):    
        coast*=int(i)
    print(f"{' * '.join(numlist)} = {coast}")
    num=coast
    step+=1
print("No more steps.")
print()
print(f"This program took {step} step(s)")
print()
print("Program ending.")
