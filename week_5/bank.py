# defining main
def main():
    greetings = input("Greeting: ").strip().lower()
    var = value(greetings)
    print(f'${vary}')

# defining value 
def value(greeting):
    if greeting.startswith("hello"):
        return 0
    elif greeting.startswith("h"):
        return 20
    else:
        return 100


if __name__=='__main__':
    main()    

