
def userinput():
     userNum=(input("Insert comma separated integers: "))
     numList=[]
     for i in userNum.split(","):
          numbers=i.strip()
          numList.append(numbers)
     return numList

def TrueList(numList):
     OikeaList=[]
     for i in numList:
          try:
               number=int(i)
               OikeaList.append(number)
          except ValueError:
               print(f"Invalid value '{i}' detected.")
     return OikeaList

def analyze(OikeaList):
    if not OikeaList: 
        print("No values to analyse.")
        return
    
    print(f"There are {len(OikeaList)} integers in the list.")
    sumlist = sum(OikeaList)
    
    
    if sumlist % 2 == 0:
        print(f"Sum of the integers is {sumlist} and it's even")
    else:
        print(f"Sum of the integers is {sumlist} and it's odd")
              
def main():
     
     print("Program starting")
     a=userinput()
     b=TrueList(a)
     analyze(b)

     print("Program ending.")  


if __name__=="__main__":
     main()
