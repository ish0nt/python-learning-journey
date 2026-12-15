"""Take price of 3 products as input(eg 99.5, 23.75, 16.15)
-print the total bill amount
-print the average price

Take a superhero name as input and check if it starts with 'S'/'s' or not.
"""

i1 = float(input("Enter the price of first product: "))
i2 = float(input("Enter the price of second product: "))
i3 = float(input("Enter the price of third product: "))

total_bill = i1 + i2 + i3
print("Your Total Bill IS:", total_bill)

avg_price = total_bill / 3
print("Average price of your products is:", avg_price)

superhero_name = input("Enter Your Superhero Name: ")
#print("Checking if it starts with 's' or 'S':\n",'S' in superhero_name or 's' in superhero_name)
print(superhero_name.startswith(('S','s')))