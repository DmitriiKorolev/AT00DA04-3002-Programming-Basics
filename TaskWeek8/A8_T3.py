def read_values() -> list[float]:
    filename = input("Insert filename: ")
    values = []
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line: 
                values.append(float(line)) 
    print()
    return values


def amount_of_values(values: list[float]) -> None:
    print(f"Amount of values {len(values)}\n")

def calculate_sum(values: list[float]) -> None:
    total = sum(values)
    print(f"Sum of values {round(total, 1)}\n")

def calculate_average(values: list[float]) -> None:
    average = sum(values) / len(values)
    print(f"Average of values {round(average, 1)}\n")

def main():
    print("Program starting.")
    values = []
    
    while True:
        print("Options:")
        print("1 - Read values")
        print("2 - Amount of values")
        print("3 - Calculate sum of values")
        print("4 - Calculate average of values")
        print("0 - Exit")
        
        choice = input("Your choice: ")
        
        if choice == "0":
            print("Exiting program.\n")
            break
        elif choice == "1":
            values = read_values()
        elif choice == "2":
            amount_of_values(values)
        elif choice == "3":
            calculate_sum(values)
        elif choice == "4":
            calculate_average(values)
    
    print("Program ending.")

if __name__ == "__main__":
    main()