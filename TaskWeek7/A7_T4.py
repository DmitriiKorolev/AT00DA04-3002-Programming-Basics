DELIMITER = ";"

class TIMESTAMP:
    def __init__(self): 
        self.weekday = ""
        self.hour = ""
        self.consumption = 0.0
        self.price = 0.0
        self.total = 0.0

def readTimestamps(PFilename, PRows):
    PRows.clear() 
    print(f"Reading file \"{PFilename}\".")
    with open(PFilename, 'r', encoding='utf-8' ) as file:
        next(file)
        for i in file:
            row=i.rstrip()
            if not row:
               continue
            columns = row.split(DELIMITER)
            Timestamp = TIMESTAMP()
            Timestamp.weekday = columns[0]
            Timestamp.hour = columns[1]
            Timestamp.consumption = float(columns[2])
            Timestamp.price = float(columns[3])
            Timestamp.total = Timestamp.consumption * Timestamp.price
            
            PRows.append(Timestamp) 


def displayTimestamps(TaimList: list[TIMESTAMP]) -> None:
    print("Electricity usage:")
    for Timestamp in TaimList:
        hour_formatted = f"{Timestamp.hour}:00"  
        print(f" - {Timestamp.weekday} {hour_formatted}, price {Timestamp.price:.2f}, consumption {Timestamp.consumption:.2f} kWh, total {Timestamp.total:.2f} €")

def main():
    print("Program starting.")
    filename = input("Insert filename: ")
    timestamps = []  
    readTimestamps(filename, timestamps) 
    displayTimestamps(timestamps) 
    
    print("Program ending.")  

if __name__=="__main__":
     main()