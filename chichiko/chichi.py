import random
import time
time.sleep(1)
print("="*100)
time.sleep(1)
print("Program starting...")
time.sleep(1)
print("="*100)
time.sleep(1)
name=input("What is you name? ")
print(f"{name} do you want to play with me in one game?")
time.sleep(1)
print("Select one of the options:")
time.sleep(1)
print("1 - Yes, why not?")
time.sleep(1)
print("O - No:")

choise=int(input("Your choice: "))
while True:
    if choise==1:

        print(f"Let's go {name}")
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("Choise weapons....You weapons ia 1 , 2 or 3?  ")
        time.sleep(1)
        print("="*100)
        time.sleep(1.5)
        print("""
            _______
        ---'   ____)
              (_____)
1:            (_____)
              (____)
        ---.__(___))""")
        time.sleep(1.5)

        print("""\n
            _______
        ---'   ____)____
                  ______)
2:             __________)
              (____)
        ---.__(___)
        """)
    
        time.sleep(1.5)
        print("""
             _______
        ---'    ____)____
                   ______)
3:                _______)
                 _______)
        ---.__________)
        """)
        time.sleep(1)
        vibor=int(input("You weapon is.......:"))
       
    elif choise==0:
        time.sleep(1)
        print("Exiting...")
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("Good bye ", name)
        time.sleep(1)
        print("="*100)
        break
        
    
    else:
        time.sleep(1)
        print("Unknown option.")
        time.sleep(1)    
        print("Do you want soon the game?")
        time.sleep(1)
        print("1 - Yes, why not?")
        time.sleep(1)
        print("O - No:")
        choise=int(input("Your choice: "))
    


    if vibor==1:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("""
            _______
        ---'   ____)
              (_____)
              (_____)
              (____)
        ---.__(___))""")
        time.sleep(1)
        print("="*100)
    elif vibor==2:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("""
            _______
        ---'   ____)____
                  ______)
               __________)
              (____)
        ---.__(___)
        """)
        time.sleep(1)
        print("="*100)
    elif vibor==3:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("""
             _______
        ---'    ____)____
                   ______)
                  _______)
                 _______)
        ---.__________)
        """)
        time.sleep(1)
        print("="*100)
    time.sleep(1)
    print("\nMy choise is...")
    time.sleep(1)
    print("="*100)
    kivi=("""
            _______
        ---'   ____)
              (_____)
              (_____)
              (____)
        ---.__(___))""")
    sakset=("""
            _______
        ---'   ____)____
                  ______)
               __________)
              (____)
        ---.__(___)
        """)
    paper=("""
             _______
        ---'    ____)____
                   ______)
                  _______)
                 _______)
        ---.__________)
        """)
    words=[kivi, sakset, paper]
    time.sleep(3)
    computer=random.choice(words)
    print(computer)
    if vibor==1 and computer==kivi:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("D    R     A    W")
        time.sleep(1)
        print("="*100)
    elif vibor==1 and computer==sakset:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("*****YOU WON*****")
        time.sleep(1)
        print("="*100)
    elif vibor==1 and computer==paper:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("*****YOU LOOSE*****")
        time.sleep(1)
        print("="*100)

    elif vibor==2 and computer==kivi:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("*****YOU LOOSE*****")
        time.sleep(1)
        print("="*100)
    elif vibor==2 and computer==sakset:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("D    R     A    W")
        time.sleep(1)
        print("="*100)
    elif vibor==2 and computer==paper:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("*****YOU WON*****")
        time.sleep(1)
        print("="*100)

    elif vibor==3 and computer==kivi:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("*****YOU WON*****")
        time.sleep(1)
        print("="*100)
    elif vibor==3 and computer==sakset:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("*****YOU LOOSE*****")
        time.sleep(1)
        print("="*100)
    elif vibor==3 and computer==paper:
        time.sleep(1)
        print("="*100)
        time.sleep(1)
        print("D    R     A    W")
        time.sleep(1)
        print("="*100)
    time.sleep(1)    
    print("Do you want soon the game?")
    time.sleep(1)
    print("1 - Yes, why not?")
    time.sleep(1)
    print("O - No:")
    choise=int(input("Your choice: "))    





