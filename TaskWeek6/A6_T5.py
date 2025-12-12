SEPARATOR = ";"
def readValues(filename: str):
    values_str=""
    with open(filename, 'r') as file:
        lines=file.readlines()
        for i, line in enumerate(lines):
            cleaned_line=line.strip()
            if cleaned_line and cleaned_line.isdigit():
                values_str+=cleaned_line
                if i<len(lines)-1:
                    values_str+=SEPARATOR
    return values_str
def analyseValues(values_str: str):
    if not values_str:
        return f"0{SEPARATOR}0{SEPARATOR}0{SEPARATOR}0.00"
    numbers_list= values_str.split(SEPARATOR)
    count=0
    total_sum=0
    greatest=0
    for num_str in numbers_list:
        if num_str.strip():
            number=int(num_str)
            count+=1
            total_sum+=number
            if number>greatest:
                greatest=number
    if count > 0:
        average=total_sum/count
    else:
        average=0.0
    formatted_average = "{:.2f}".format(average)
    results = f"{count}{SEPARATOR}{total_sum}{SEPARATOR}{greatest}{SEPARATOR}{formatted_average}"
    return results
def display_results(filename:str,results:str):
    print("#### Number analysis - START ####")
    print(f'File "{filename}" results:')
    print("Count;Sum;Greatest;Average")
    print(results)
    print()
    print("#### Number analysis - END ####")
def main():
    print("Program starting.")
    filename=input("Insert filename: ")
    values_str = readValues(filename)
    analysis_results = analyseValues(values_str)
    display_results(filename, analysis_results)
    print("Program ending.")
if __name__ == "__main__":
    main()