#1 print all odd numbers from from 1 to 20.

for i in range(1, 21, 2):
    print(i)

#2. print the table of 57
print("\n")
for i in range(51,571):
    if i%57 == 0:
        print(i)

#3. print all multiple of 3 from 1 to 50 but skip 15.
print("\n")
for i in range (1, 51):
    if i == 15:
            print("skip")
            continue
    if i%3 == 0:
        print(i)
    
#4. 
"""take twob integer a and b as input.
find and print the first no. betn 1 and 1000
that is divisIBLE by both numbers"""

print("\n")
a = int(input("Enter the first number: "))     
b = int(input("Enter the second number: "))
num = range(1, 1001)
for i in num:
     if i%a == 0 and i%b == 0:
          print(i)
          break
else:
     print("Number not found")