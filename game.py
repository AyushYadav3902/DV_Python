import random
secret = random.randint(1, 100)
attempt = 0
while(True):
    guess = int(input("Enter the No:"))
    attempt += 1

    if(guess == secret):
        print("You guessed it right in", attempt, "attempts")
        break;      
    elif(guess < secret):
        print("You guessed it wrong! Enter a larger number")

    elif(guess > secret):
        print("You guessed it wrong! Enter a smaller number")