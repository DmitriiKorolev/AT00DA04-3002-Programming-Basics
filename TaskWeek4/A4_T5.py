print("Program starting.")
print()
start=int(input("Insert starting point: "))
stopp=int(input("Insert stopping point: "))
inspection=int(input("Insert inspection point: "))
print()
if start>=stopp:
        print("Starting point value must be less than the stopping point value.")
if inspection < start or inspection > stopp:
        print("Inspection value must be within the range of start and stop.")
        print()
        print("Program ending.")
        
else:
    print(f"First loop - inspection with break:")        
    for i in range(start, stopp):
        if i==(inspection):
            break
        print(i, end=" ")
    print()
    print(f"Second loop - inspection with continue:")
    for i in range(start, stopp):
        if i==(inspection):
            continue
        print(i, end=" ")
    print()
    print()
    print("Program ending.")
   
    

   