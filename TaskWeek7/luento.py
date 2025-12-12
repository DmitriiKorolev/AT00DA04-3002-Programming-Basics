# def readFile(Filename):
#     Filehandler= open(Filename, 'r')
#     Content=""
#     Row=Filehandler.readline
#     while Row !='':
#         Content=Content+Row
#         print(f"Mik' row on t'ss' kohta{Row}")
#         print(f"Mik' ihmeen Content : {Content}")
#         Row=Filehandler.readline()
#     Filehandler.close()
#     return None


# def main() -> None:
#     print("Program starting.:")
#     print("This program can read a file.")
#     Filename = input("Insert filename: ")
#     FileContent=readFile(Filename)
#     print(f"#### START {Filename} ####")
#     print(FileContent)
#     print(f"#### END {Filename} ####")
#     return None

# if __name__=="___main___":
#     main()




# def writeFile(PFilename, PContent) -> None:
#     Filehandle=open(PFilename,'w')
#     Filehandle.write(PContent)
#     Filehandle.close()
#     print("Writing...")
#     return None

# def main() -> None:
#     print("Program starting")
#     FirstName = input("Insert first name: ")
#     LastName= input("Insert last name: ")
#     Filename= input("Insert filename: ")
#     Content="{}\n{}\n".format(FirstName, LastName)
#     writeFile(Filename, Content)
#     print("Program ending")
#     return None

# if __name__=="__main__":
#     main()

LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DELIMITER=';'

def readFile(PFilename)-> str:
     Content=""
     FileHandle=open(PFilename, 'r')
     Row=FileHandle.readline()
     while Row !='':
          Content +=Row
          Row=FileHandle.readline()
     FileHandle.close
     return Content

def writeFile()-> None:
     return None

def appendFile() -> None:
     return None

def rot()-> str:
     newContent=""
     return newContent

def getlocation(locationid):
     Location="unknow"
     if locationid==1:
          Location="Galba's palace"
     elif locationid==2:
            Location="Otho's palace"
     elif locationid==3:
          Location="Vitellius palace"
     elif locationid==4:
          Location="Vespasians palace"
     return Location

def main() -> None:
    print("Travel starting.")
    PlayerProgressFilename="player_progress.txt"
    Progress=readFile(PlayerProgressFilename)
    print(Progress)
    LastProgress = Progress.strip().split('\n')[-1].split[DELIMITER]
    CurrentLocationid= int(LastProgress[0])
    CurrentLocation=getlocation(CurrentLocationid)
    NextLocationid=int(LastProgress[1])
    NextLocation=getlocation(NextLocationid)
    passPhrase=LastProgress[2]

    print(f"Currently at {CurrentLocation}.")
    print(f"Travelling to {NextLocation}.")
    print(f"...Arriving to the {NextLocation}.")
    print("Passing the guard at the entrance.")
    
    
    return None



if __name__=="__main__":
     main()
