DELIMITER = ";"

class TIMESTAMP:
    def __init__(self): 
        self.weekday = ""
        self.hour = ""
        self.consumption = 0.0
        self.price = 0.0
        self.total = 0.0

class DAY_USAGE:
    def __init__(self, weekday: str):
        self.weekday = weekday
        self.total_consumption = 0.0  
        self.total_cost = 0.0        

def readTimestamps(PFilename, PRows): 
    PRows.clear()
    print(f"Reading file \"{PFilename}\".")
    with open(PFilename, 'r', encoding='utf-8' ) as file:
        next(file)
        for i in file:
            row = i.rstrip()
            if not row:
               continue
            columns = row.split(DELIMITER)
            timestamp = TIMESTAMP()
            timestamp.weekday = columns[0]
            timestamp.hour = columns[1]
            timestamp.consumption = float(columns[2])
            timestamp.price = float(columns[3])
            timestamp.total = timestamp.consumption * timestamp.price
            PRows.append(timestamp)

def displayTimestamps(timestamps: list[TIMESTAMP]) -> None:
    print("Electricity usage:")
    for timestamp in timestamps:
        hour_formatted = f"{timestamp.hour}:00"  
        print(f" - {timestamp.weekday} {hour_formatted}, price {timestamp.price:.2f}, consumption {timestamp.consumption:.2f} kWh, total {timestamp.total:.2f} €")

def analyseTimestamps(timestamps: list[TIMESTAMP], results: list[DAY_USAGE]) -> None: 
    print("Analysing timestamps.")
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturnday", "Sunday"]
    
    
    for weekday in weekdays:
        day_usage = DAY_USAGE(weekday)
        results.append(day_usage)
    
    
    for timestamp in timestamps:
        for day_usage in results:
            if timestamp.weekday == day_usage.weekday:
                day_usage.total_consumption += timestamp.consumption
                day_usage.total_cost += timestamp.total

def displayResults(days_usage: list[DAY_USAGE]) -> None:
    print("Displaying results.")
    print("### Electricity consumption summary ###")
    for day in days_usage:
        print(f" - {day.weekday} usage {day.total_consumption:.2f} kWh, cost {day.total_cost:.2f} €")
    print("### Electricity consumption summary ###")

def main():
    print("Program starting.")
    filename = input("Insert filename: ")
    
    timestamps = []
    readTimestamps(filename, timestamps)
        
    days_usage = []
    analyseTimestamps(timestamps, days_usage)
    displayResults(days_usage)
    
    print("Program ending.")

if __name__ == "__main__":
    main()