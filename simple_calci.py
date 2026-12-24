#calculator 
a = float(input("Enter your first no: "))
b = float(input("Enter your second no: "))
op = input("Enter the operation (+, -, *, /, %, **): ")

if op== "+":
    print("the sum is ", a+b)
elif op== "-":
    print("the difference is ", a-b)
elif op== "*":
    print("the product is ", a*b)
elif op== "/":
    if b==0:
        print("Division by zero is not allowed")
    else:
        print("the quotient is ", a/b)
elif op== "%":
    if b==0:
        print("Division by zero is not allowed")
    else:
        print("the remainder is ", a%b)
elif op== "**":
    print("the power is ", a**b)
else:
    print("Invalid operation")  