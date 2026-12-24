#Break 
#multiples of 3 ( 1 to 50) => break at 21

for i in range (0 , 51):
    if (i == 21):
        print("point break (Thor)")
        break
    if (i % 3 == 0):
        print(i)
    


#continue 
#multiples of 3 ( 1 to 50) => skip 21
print("\n")
for i in range (0 , 51):
    if (i == 21):
         print("we are skipping 21")
         continue
    if (i % 3 == 0):
        print(i)
print("end of loop")