with open('introductions.txt', 'w', encoding='utf-8') as file:
     file.write("my name is Dmitrii\nIm live in Helsinki")


hobbies=["football","box","hockay"]
with open('hobbies.txt', 'w', encoding='utf-8') as file:
    for line in hobbies:
        file.write(line + "\n")
with open('hobbies.txt', 'a', encoding='utf-8') as file:
    file.write("pastafarianstvo")