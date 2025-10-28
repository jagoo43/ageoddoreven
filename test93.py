age = input("Enter your age: ")
if age.isdigit():
    age = int(age)
    if 0 < age < 150:
        if age % 2 == 0:
            print("Age is valid and even.")
        else:
            print("Age is valid and odd.")
    else:
        print("Invalid age range.")
else:
    print("Invalid input.")