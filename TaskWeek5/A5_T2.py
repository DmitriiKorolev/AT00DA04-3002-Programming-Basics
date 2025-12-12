def main():
    print("Program starting.")
    word=input("Insert word: ")
    print()
    frameWord(word) 
    print()
    print("Program ending.")
    return None
def frameWord(Pword):
    a=(len(Pword))
    b=a+4
    print("*"*b)
    print(f"* {Pword} *")
    print("*"*b)
    return None
main()
