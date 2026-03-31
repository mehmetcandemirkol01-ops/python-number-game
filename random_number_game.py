import random
random_number = random.randint(1, 100)
hp = 100

while True:
    print("HP: ",hp)
    guesses_number = int(input("Guess a number: "))
    
    if guesses_number > random_number:
        print("Guess lower!!!")
        hp = hp - 10
        if hp == 0:
            print("Game Over")
            break
    
    elif guesses_number < random_number:
        print("Guess higher!!!")
        hp = hp - 10
        if hp == 0:
            print("Game Over")
            break
        
    else:
        print("Well done, that’s the correct guess :)")
        break