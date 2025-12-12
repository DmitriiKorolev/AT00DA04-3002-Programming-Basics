WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturnday", "Sunday",)
def readFile(PFilename: str, PRows: list[str]) -> None:
    PRows.clear()
    print(f'Reading file "{PFilename}".')
    with open(PFilename, 'r', encoding='utf-8') as file:
         next(file)

         for i in file:
              clean=i.strip()
              if clean:
                   PRows.append(clean)

def analyseTimestamps(PRows: list[str], PResults: list[str]) -> None:
    print("Analysing timestamps.")
    
    counter = [0, 0, 0, 0, 0, 0, 0]

    for row in PRows:
        
        if row.startswith("Monday"):
            counter[0] += 1
        elif row.startswith("Tuesday"):
            counter[1] += 1
        elif row.startswith("Wednesday"):
            counter[2] += 1
        elif row.startswith("Thursday"):
            counter[3] += 1
        elif row.startswith("Friday"):
            counter[4] += 1
        elif row.startswith("Saturnday"):
            counter[5] += 1
        elif row.startswith("Sunday"):
            counter[6] += 1
    for i, weekday in enumerate(WEEKDAYS):
        PResults.append(f" - {weekday} {counter[i]} stamps")


def displayResults(PResults: list[str]) -> None:
    print("Displaying results.")
    print("### Timestamp analysis ###")
    for i in PResults:
        print(i)
    print("### Timestamp analysis ###")


def main():
    print("Program starting")
    
    rows = []
    results = []
    
    filename = input("Insert filename: ")
    readFile(filename, rows)
    analyseTimestamps(rows, results)
    displayResults(results)
    
    print("Program ending.")  


if __name__=="__main__":
     main()
