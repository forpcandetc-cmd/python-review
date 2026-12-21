#Tamrin1 

import csv
with open("scores_session05.csv", encoding="utf-8") as f:
    readers = csv.DictReader(f)
    sum = 0
    gam = 0
    for reader in readers:
        num = reader['score']
        sum += int(num)
        gam +=1
    avg = sum / gam
    print(avg)


#Tamrin2

values = ["10", "abc", "25", "", "7"]

total = 0

with open("errors_session05.log", "w") as file:
    for value in values:
        try:
            number = int(value)
            total += number

        except ValueError:
            file.write(value + "\n")

print("Total:", total)



#Tamrin3


from helpers_session05 import calc,clean

print(calc(10, 5, '+'))
print(clean([" Ali ", "Sara", "", "Ali", " Reza "]))