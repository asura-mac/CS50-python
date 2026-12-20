# import random
import random
while True:
    try:
        # take numeric input
        n = int(input("Level: "))
        # if level is greater than 0 then only proceed
        if n > 0:
            break
    # handle eof error
    except ValueError:
        pass
# making secret number
secret = random.randint(1,n)
while True:
    try:
        # promt for guess number
        guess = int(input("Guess: "))
        # checking for negative guess if yes then continue the loop
        if guess < 0:
            continue
    # handle value error
    except ValueError:
        continue
    # if guess is larger than secret
    if guess > secret:
        print("Too large")
    # if guess is smaller than secret
    elif guess < secret:
        print("Too small")
    # if guess is equal to secret
    elif guess == secret:
        print("Just right!")
        break