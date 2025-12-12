print("Program starting.")
print("Testing decision structures.")
index=int(input("Insert an integer: "))
print("Options:")
print("1 - In one multi-branched decision")
print("2 - In multiple independent if-statements")
print("0 - Exit")
choice=int(input("Your choice: "))
if choice==1:
    print("Using one multi-branched decision structure.")
    if index>=400:
        result=index+44
        print(f"Result is {result}")
    elif index>=200:
        result=index+22
        print(f"Result is {result}")
    elif index>=100:
        result=index+11
        print(f"Result is {result}")
    else:
        result = index
        print(f"Result is {result}")

elif choice==2:
    print("Using multiple independent if-statements structure.")
    result=index
    if index>=400:
        result=result+44       
    if index>=200:
        result=result+22
    if index>=100:
        result=result+11
    print(f"Result is {result}")
elif choice==0:
    print("Exiting...")
else:
    print("Unknown option.")
print("\nProgram ending.")
    