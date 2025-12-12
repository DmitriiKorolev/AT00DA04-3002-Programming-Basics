print("Program starting")
print("This program can read a file.")
filename=input("Insert filename: ").strip()
try:
    with open(filename, 'r', encoding='utf-8') as file:
        content=file.read()
        print(f'#### START {filename} ####')
        print(content)
        
        print(f"#### END {filename} ####")
        print("Program ending.")
except FileNotFoundError:
    print(f"virhe: file '{filename}' is not found!")