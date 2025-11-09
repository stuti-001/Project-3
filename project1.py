#####GUESS THE NUMBER#####

import random
target = random.randint(1,100)

while True:
    userChoice = (input("Guess the target OR quit (Q): "))
    if(userChoice=="Q"):
       break

    userChoice = int(userChoice) 
    if(userChoice == target):
        print("Sucess : Correct Answer")
        break
    elif(userChoice < target):
        print("your number was too small.Take a bigger guess")
    else:
        print("you number is too big...Take a smaller guess")

print("----GAME OVER----")
    



