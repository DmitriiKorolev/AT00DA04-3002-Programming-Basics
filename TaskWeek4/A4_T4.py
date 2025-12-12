print("Program starting.")
print()
text=[]
while True:
    words=input("Insert word (empty stops): ")
   
    if words=="":
        break
    text.append(words)
print("\nYou inserted:")
wordscount=len(text)
print(f"- {wordscount} words")
characters=0
for i in text:
    a=len(i)
    characters+=a
print(f"- {characters} characters")
print()
print("Program ending.")
    