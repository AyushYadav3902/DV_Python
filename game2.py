low = 1
high = 100
attempt = 0
while(low<=high):
    guess = (low+high)/2
    attempt += 1
    answer = input(f"is your number {guess} h/l/c")
    if (answer == "c"):
       print(f"the answer is correct you got in {attempt}")
       break;

    if(answer == "l"):
        low = guess +1

    if(answer =="h"):
        high = guess-1