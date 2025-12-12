print("Program starting.\nString comparions")
word=input("Insert first word: ")
character=input("Insert a character: ")
if character in word:
    print(f"Word \"{word}\" contains character \"{character}\"")
else:
    print(f"Word \"{word}\" doesn't contains character \"{character}\"")
second_word=input("Insert second word: ")
if word<second_word:
    print(f"The first word \"{word}\" is before the second word \"{second_word}\" alphabetically.")
elif word>second_word:
    print(f"The second word {second_word} is before the first word {word} alphabetically.")
else:
    print(f"Both inserted words are the same alphabetically, \"{word}\"")
print("Program ending.")