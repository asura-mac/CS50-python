# make a dictionary
grocery = {}
while True:
    try:
        # taking input in lower case
        item = input().lower().strip()
        # assiging every key to 1 and +1 if it is repeated
        if item not in grocery:
            grocery[item] = 1
        else:
            grocery[item] += 1
    # handle eof error
    except EOFError:
        print()
        break
# printing every item in upper case and sorted alphabetically
for item in sorted(grocery):
    print(f"{grocery[item]} {item.upper()}")