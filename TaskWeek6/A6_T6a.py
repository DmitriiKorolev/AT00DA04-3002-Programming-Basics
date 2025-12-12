LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def shiftCharacter(char, alphabet):
   
    if char not in alphabet:
        return char
    index = alphabet.index(char)
    new_index = (index + 13) % len(alphabet)
    return alphabet[new_index]

def rot13(text):
    
    result = []
    for char in text:
        if char in LOWER_ALPHABETS:
            result.append(shiftCharacter(char, LOWER_ALPHABETS))
        elif char in UPPER_ALPHABETS:
            result.append(shiftCharacter(char, UPPER_ALPHABETS))
        else:
            result.append(char)
    return ''.join(result)

def writeFile(filename, content):
    
     with open(filename, 'w', encoding='UTF-8') as file:
        file.write(content)

def main():
    print("Program starting.")
    print()
    print("Collecting plain text rows for ciphering.")
    
    rows = []
    while True:
        row = input("Insert row(empty stops): ")
        if row == "":
            break
        rows.append(row)
    
    ciphered_rows = []
    for row in rows:
        ciphered_row = rot13(row) 
        ciphered_rows.append(ciphered_row)
    
    print("\n#### Ciphered text ####")
    for ciphered_row in ciphered_rows:
        print(ciphered_row)
    print()
    print("#### Ciphered text ####")
    filename = input("Insert filename to save: ")
    if filename == "":
        print("File name not defined.")
        print("Aborting save operation.")
    else:
        content = '\n'.join(ciphered_rows) + '\n'
        writeFile(filename, content) 
        print("Ciphered text saved!")
    
    print("Program ending.")

if __name__ == "__main__":
    main()