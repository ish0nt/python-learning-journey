#conditional statements

age = int(input("Enter your age: "))

if age>= 18:
    print("You are an adult!")
    print("You can vote!")
elif age < 0:
    print("Invalid age")
else:
    print ("You are not an adult!")
    print("Not eligible")