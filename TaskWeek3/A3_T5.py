print("Program starting.")
print()
print("Options:")
print("1 - Celsius to Fahrenheit")
print("2 - Fahrenheit to Celsius")
print("0 - Exit")
choices=int(input("Your choice: "))
if choices==1:
    Celsius=(float(input("Insert the amount of Celsius: ")))
    print(f"{round(Celsius,1)} °C equals to {round(Celsius*1.8+32, 1)} °F")
elif choices==2:
    Farengate=float(input("Insert the amount of Fahrenheit: "))
    Celsius=(Farengate-32)/1.8
    print(f"{round(Farengate,1)} °F equals to {round(Celsius, 1)} °C")
elif choices == 0:
    print("Exiting...")
else:
    print("Unknown option.")
print()
print("Program ending.")