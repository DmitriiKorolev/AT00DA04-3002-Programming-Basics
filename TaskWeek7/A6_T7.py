LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DELIMITER=';'

def rot13(text):
    result=""
    for i in text:
        if i in LOWER_ALPHABETS:
            position=LOWER_ALPHABETS.find(i)
            new_position=(position+13)%26
            result+=LOWER_ALPHABETS[new_position]
    
        elif i in UPPER_ALPHABETS:
            position=UPPER_ALPHABETS.find(i)
            new_position=(position+13)%26
            result+=UPPER_ALPHABETS[new_position]
        else:
            result+=i
    return result

def decoding():
    userText=input("Insert your text: ")
    deco=rot13(userText)
    print(deco)


def locations(locid):
    if locid == "0":
        return "Home"
    elif locid == "1":
        return "Galba's palace"
    elif locid == "2":
        return "Otho's palace"
    elif locid == "3":
        return "Vitellius' palace"
    elif locid == "4":
        return "Vespasian's palace"
    else:
        return "Unknown location"
    
def progressread():
    with open('player_progress.txt', 'r', encoding='utf-8') as file:
        allLines=file.readlines()
        lastLines=allLines[-1].strip()
        Currentlyplace=lastLines.split(';')[0]
        Nextplace=lastLines.split(';')[1]
        password=lastLines.split(';')[2]
      
        start= locations(Currentlyplace)
        nextStep=locations(Nextplace)
        print(f"Currently at {start}.")
        print(f"Travelling to {nextStep}...")
        print(f"...Arriving to the {nextStep}")
        print("Passing the guard at the entrance.")
        decoded_password=rot13(password)
        print(f"\"{decoded_password.capitalize()}!\"")
        return Currentlyplace, Nextplace, password
        

def travelling(Nextplace, password):
    print("Looking for the message in the palace...")
    message=f"{Nextplace}_{password}.gkg"
    with open(message, 'r', encoding='utf-8') as file:
        mes=file.read()
        print("Ah, there it is! Seems cryptic.")
        mestranslate=rot13(mes)
        print("Deciphering Emperor's message...")
        PlainVersion=f"{Nextplace}-{rot13(password)}.txt"
        with open(PlainVersion, 'w', encoding='utf-8') as file:
            file.write(mestranslate)
        print("[Game] Progress autosaved!")
        findpassword=nextPassword(mes)
        return findpassword

        
def nextPassword(message):
    pasline=message.split("\n")
    for i in pasline:
        if 'Arkg cnffcurer:' in i:  
            found_password = i.split(':')[1].strip()
            return found_password 
    return None   


def main():
    print("Travel starting")
    Currentlyplace, Nextplace, password = progressread()
    seuravasalasana=travelling(Nextplace, password)
    if seuravasalasana:
        next_palace = str(int(Nextplace) + 1)
        
        with open('player_progress.txt', 'a', encoding='utf-8') as f:
            f.write(f"{Nextplace};{next_palace};{seuravasalasana}\n")


    print("Looks like I've got now the plain version copy of the Emperor's message.")
    print("Time to leave...")
    print("Travel ending.")


if __name__=="__main__":
     main()
