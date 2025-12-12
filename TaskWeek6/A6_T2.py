print("Program starting.")
name=input("Insert first name: ")
sukunimi=input("Insert last name: ")
filename=input("Insert filename: ")
with open(filename, 'w', encoding='utf-8') as file:
    file.write(f"{name}\n{sukunimi}\n")
print("Program ending.")