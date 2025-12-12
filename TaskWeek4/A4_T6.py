print("Program starting.")
num=int(input("Insert a positive integer: "))
count=0

print(num, end="")
while num!=1:
        
    if num%2==0:
        num=num//2
    else:
        num=num*3+1
    print(f" -> {num}", end="")
    count += 1
print()
print(f"Sequence had {count} total steps.")
print()
print("Program ending.")    
   
    
    
    

    