def askIntByte(PPrompt: str) -> int:
    Feed = input(PPrompt)
    
    try:
        float_value = float(Feed)
        
        if not float_value.is_integer():
            raise ValueError(f'"{Feed}" is non-numeric value.')
        
        int_value = int(float_value)
        
        if not (0 <= int_value <= 255):
            raise Exception(f'Value "{Feed}" is out of the range 0-255.')
        
        return int_value
        
    except ValueError:
        raise ValueError(f'"{Feed}" is non-numeric value.')

def createHex(PRed: int, PGreen: int, PBlue: int) -> str:
    return f"#{PRed:02x}{PGreen:02x}{PBlue:02x}"

def main():
    print("Program starting.")

    try:
        red = askIntByte("Insert red: ")
        green = askIntByte("Insert green: ")
        blue = askIntByte("Insert blue: ")
        
        hex_color = createHex(red, green, blue)
        
        print("RGB Details:")
        print(f"- Red {red}")
        print(f"- Green {green}")
        print(f"- Blue {blue}")
        print(f"- Hex {hex_color}")
        print(f"- R-byte(base-2): {red:08b}")
        print(f"- G-byte(base-2): {green:08b}")
        print(f"- B-byte(base-2): {blue:08b}")
        
    except Exception as e:
        print(str(e))
        print("Couldn't perform the designed task due to the invalid input values.")

    print("Program ending.")

if __name__ == "__main__":
    main()