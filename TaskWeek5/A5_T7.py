DELIMITER=","

def collectWords():
    
    userlist=[]
    
    while True:
        a=input("Insert word(empty stops): ")
        if a=="":
            break
        userlist.append(a)
        
    return DELIMITER.join(userlist)
               

def analyseWords(text):
    word_list = text.split(DELIMITER)
    
    count2=len(word_list)
    print(f"- {count2} Words")
    
    count = sum(len(i) for i in word_list)
    print(f"- {count} Characters")
   
    Avg=float(count/count2)
    print("- {:.2f} Average word length".format(Avg))
   
    
    return None

def main():
    print("Program starting.")
    Ulist =collectWords()
    analyseWords(Ulist)
    print("Program ending.")
main()