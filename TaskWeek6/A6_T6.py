LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def rot13_cipher(text):
    result = []
    for char in text:
        if char in LOWER_ALPHABETS:
            index = LOWER_ALPHABETS.index(char)
            new_index = (index + 13) % 26
            result.append(LOWER_ALPHABETS[new_index])
        elif char in UPPER_ALPHABETS:
            index = UPPER_ALPHABETS.index(char)
            new_index = (index + 13) % 26
            result.append(UPPER_ALPHABETS[new_index])
        else:
            result.append(char)
    return ''.join(result)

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
        ciphered_row = rot13_cipher(row)
        ciphered_rows.append(ciphered_row)
    
    
    print("\n#### Ciphered text ####")
    for ciphered_row in ciphered_rows:
        print(ciphered_row)
    
    filename = input("Insert filename to save: ")
    if filename == "":
        print("File name not defined.")
        print("Aborting save operation.")
    else:
        with open(filename, 'w') as file:
            for ciphered_row in ciphered_rows:
                file.write(ciphered_row + '\n')
        print("Ciphered text saved!")
    
    print("Program ending.")

if __name__ == "__main__":
    main()