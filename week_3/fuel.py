# making an infinte loop
while True:
    try:
        # taking input as string
        fuel = input('Fraction : ')
        # spliting by /
        x,y = fuel.split('/')
        # making them int
        x = int(x)
        y = int(y)
        # checking if they are negative or more than 1 or zeroDivisionError
        if x > y or x < 0 or y <= 0 :
            continue
        break
    # checking for value error
    except ValueError:
        pass

#if  percentage is less than 1 then print E
if (x / y) * 100 <= 1:
    print('E')
#if  percentage is more than 99 then print F
elif (x / y) * 100 >= 99:
    print('F')
#otherwise print the percentage
else:
    print((x / y) * 100, '%') 
