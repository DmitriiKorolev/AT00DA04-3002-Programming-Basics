print("Program starting.")
print("Welcome to the unit converter program!")
print("Follow the menu instructions below.")
print()
print("Options:")
print("1 - Length")
print("2 - Weight")
print("0 - Exit")

choice=int(input("Your choice: "))
if choice==1:
    print()
    print("Length options:")
    print("1 - Meters to kilometers")
    print("2 - Kilometers to meters")
    print("0 - Exit")
    choice1=int(input("Your choice: "))
    if choice1==1:
        metrs=float(input("Insert meters: "))
        km=metrs/1000
        print(f"{round(metrs,1)} m is {round(km,1)} km")
    elif choice1==2:
        km=float(input("Insert kilometers: "))
        metrs=km*1000
        print(f"{round(km,1)} km is {round(metrs,1)} m")
    elif choice1==0:
        print("Exiting...")
    else:
        print("Unknown option.")    
elif choice==2:
    print()
    print("Weight options:")
    print("1 - Grams to pounds")
    print("2 - Pounds to grams")
    print("0 - Exit")
    choice2=int(input("Your choice: "))
    if choice2==1:
        grams=float(input("Insert grams: "))
        pound=grams/453.59237
        print(f"{round(grams,1)} g is {round(pound,1)} lb")
    elif choice2==2:
        pound=float(input("Insert pound: "))
        grams=pound*453.59237
        print(f"{round(pound,1)} lb is {round(grams,1)} g")
    elif choice2==0:
        print("Exiting...")
    else:
        print("Unknown option.") 
elif choice==0:
    print()
    print("Exiting...")
else:
    print("Unknown option.") 
print()  
print("Program ending.")
