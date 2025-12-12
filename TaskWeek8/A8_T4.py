from datetime import datetime

MONTHS = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
)

WEEKDAYS = (
    "Monday", "Tuesday", "Wednesday", "Thursday", 
    "Friday", "Saturday", "Sunday"
)

def readTimestamps(filename: str) -> list[datetime]:
    timestamps = []
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line:
                timestamps.append(datetime.strptime(line, '%Y-%m-%dT%H:%M'))
    return timestamps

def calculateYears(year: int, timestamps: list[datetime]) -> int:
    count = 0
    for ts in timestamps:
        if ts.year == year:
            count += 1
    return count

def calculateMonths(month: str, timestamps: list[datetime]) -> int:
    count = 0
    month_index = MONTHS.index(month) + 1
    for ts in timestamps:
        if ts.month == month_index:
            count += 1
    return count

def calculateWeekdays(weekday: str, timestamps: list[datetime]) -> int:
    count = 0
    weekday_index = WEEKDAYS.index(weekday)
    for ts in timestamps:
        if ts.weekday() == weekday_index:
            count += 1
    return count

def main():
    print("Program starting.")
    
    filename = input("Insert filename: ")
    timestamps = readTimestamps(filename)
    
    while True:
        print("Options:")
        print("1 - Calculate amount of timestamps during year")
        print("2 - Calculate amount of timestamps during month") 
        print("3 - Calculate amount of timestamps during weekday")
        print("0 - Exit")
        
        choice = input("Your choice: ")
        
        if choice == "0":
            print("Exiting program.\n")
            break
        elif choice == "1":
            year = int(input("Insert year: "))
            count = calculateYears(year, timestamps)
            print(f"Amount of timestamps during year '{year}' is {count}\n")
        elif choice == "2":
            month = input("Insert month: ")
            count = calculateMonths(month, timestamps)
            print(f"Amount of timestamps during month '{month}' is {count}\n")
        elif choice == "3":
            weekday = input("Insert weekday: ")
            count = calculateWeekdays(weekday, timestamps)
            print(f"Amount of timestamps during weekday '{weekday}' is {count}\n")
    
    print("Program ending.")

if __name__ == "__main__":
    main()