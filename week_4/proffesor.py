# importing random
import random
# defining main
def main():
    # getting level and score
    level = get_level()
    score = 0
    # ten times
    for _ in range(10):
        # setting wrong to zero
        wrong = 0
        # getting integer for x and y
        x = get_integer(level)
        y = get_integer(level)

        # checking 3 times
        for __ in range (3):
            # printing x + y expression
            print(f"{x} + {y} = ")
            # try for answer
            try:
                answer = int(input())
                # if wrong show eee and update wrong
                if answer != x + y:
                    print("EEE")
                    wrong += 1
                # if correct update score
                else:
                    score += 1
                    break
            # except value error then upadte wrong
            except ValueError:
                wrong =+ 1
                print("EEE")

            # checking wrong for 3
            if wrong == 3:
                print(f"{x} + {y} = {x+y}")
                break
    # showing score
    print(f"Score: {score}")
                
                

















# define get level
def get_level():
    while True:
        # try prompting level
        try:
            level = int(input("Level: "))
            if level > 0 and level < 4:
                return level
        # except valur error
        except ValueError:
            pass

# define getting integer
def get_integer(level):
    if level == 1:
        x = random.randint(0,9)
    elif level == 2:
        x = random.randint(10,99)
    elif level == 3:
        x = random.randint(100,999)
    else:
        raise ValueError
    return x

if __name__ == "__main__":
    main()