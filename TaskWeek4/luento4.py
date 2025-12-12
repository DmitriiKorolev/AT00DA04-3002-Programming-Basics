print("Program started...")
tunnus=input("Insert your name: ")
if tunnus=="omaNimi":
    age=int(input("Insert your age: "))
    if age>=18:
        user=input("Do you admin?\nyes/no: ")
        if user=="yes":
            print("Admin vallikko")
            print(1)
            print(2)
            print(3)
        else:
            print("user vallikko")
            print(1)
            print(2)     
    else: 
        print("age is small")
