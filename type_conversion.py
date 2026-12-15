#typeconversion & typecasting
age = input("Enter your age: ") #type is string

new_age = int(age) + 1 
print(new_age) #here type is int

print(float(new_age)) #changing  type from int to float

print(1 + 2.5) #type conversion will happen automatically beacause of interpreter

print(1 + int(2.5)) # .5 will be ignored because of typecasting to int

#Sum program a,b= sum

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
sum = a + b
print("sum:",sum)