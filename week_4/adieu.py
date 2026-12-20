# import library
import inflect  
# make an empty list
names = []
# make the tools store in a variable to use in future
p = inflect.engine()
while True:
    try:
        # taking input in list
        name = input("Name : ")
        names.append(name)
    # handle value error and break
    except EOFError:
        print()
        break
# print adieu names
print(f"Adieu, adieu, to {p.join(names)}")