
def collectInt():
     numersList=[]
     while True:
          usrNum=int(input("Insert positive integer (negative stops): "))
          if usrNum<0:
               print("Stopped collecting positive integers.")
               break
          numersList.append(usrNum)
          
     return numersList


def output(numerList):
     print(f"Displaying {len(numerList)} integers:")

     index = 0
     for i in numerList:
          ordinal = index + 1 
          print(f"-index {index} => Ordinal {ordinal} => Integer {i}")
               
          index += 1
                  
def main():
     
     print("Program starting")
     print("Collect positive integers.")
     a=collectInt()
     output(a)   
     print("Program ending.")  



if __name__=="__main__":
     main()
