print("Program starting.")
print("This program analyses a list of names from a file.")
filename = input("Insert filename to read: ")
print(f'Reading names from "{filename}".')
print("Analysing names...")


nameCount = 0
all_names = ""
shortest_name = None
longest_name = None
average = 0

with open(filename, 'r', encoding='utf-8') as file:
    for line in file:
        cleaned_line = line.strip()
        if not cleaned_line:
            continue
        names_in_line = cleaned_line.split(';')
        for name in names_in_line:
            clean_name = name.strip()
            if not clean_name:
                continue
            if all_names:
                all_names += ";" + clean_name
            else:
                all_names = clean_name
            nameCount += 1
            average += len(clean_name)
            if shortest_name is None or len(clean_name) < len(shortest_name):
                shortest_name = clean_name
            if longest_name is None or len(clean_name) > len(longest_name):
                    longest_name = clean_name    
average_length = average / nameCount
print("Analysis complete!")
print("#### REPORT BEGIN ####")
print(f"Name count - {nameCount}")
print(f"Shortest name - {len(shortest_name)} chars")
print(f"Longest name - {len(longest_name)} chars")
print(f"Average name - {average_length:.2f} chars")
print(f"#### REPORT END ####")
print("Program ending.")
