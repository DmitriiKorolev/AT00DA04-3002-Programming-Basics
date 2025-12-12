def main():
    print("Program starting.")
    
    try:
        # Ввод значений
        red_input = input("Insert red: ")
        red = int(red_input)
        if not (0 <= red <= 255):
            raise Exception(f'Value "{red_input}" is out of the range 0-255.')
        
        green_input = input("Insert green: ")
        green = int(green_input)
        if not (0 <= green <= 255):
            raise Exception(f'Value "{green_input}" is out of the range 0-255.')
        
        blue_input = input("Insert blue: ")
        blue = int(blue_input)
        if not (0 <= blue <= 255):
            raise Exception(f'Value "{blue_input}" is out of the range 0-255.')
        
        # Если все значения корректны, выводим RGB детали
        print("RGB Details:")
        print(f"- Red {red}")
        print(f"- Green {green}")
        print(f"- Blue {blue}")
        print(f"- Hex #{red:02x}{green:02x}{blue:02x}")
        print(f"- R-byte(base-2): {red:08b}")
        print(f"- G-byte(base-2): {green:08b}")
        print(f"- B-byte(base-2): {blue:08b}")
        
    except ValueError:
        # Это сработает при int() ошибке (не число или дробное число)
        # Нужно определить какое значение вызвало ошибку
        if 'red_input' in locals():
            if 'green_input' in locals():
                print(f'"{blue_input}" is non-numeric value.')
            else:
                print(f'"{green_input}" is non-numeric value.')
        else:
            print(f'"{red_input}" is non-numeric value.')
        print("Couldn't perform the designed task due to the invalid input values.")
    
    except Exception as e:
        # Это сработает для ошибок диапазона
        print(str(e))
        print("Couldn't perform the designed task due to the invalid input values.")
    
    print("Program ending.")

if __name__ == "__main__":
    main()