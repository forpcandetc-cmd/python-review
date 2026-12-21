#Tamrin1 

import csv
with open("scores_session05.csv", "r") as file:
    reader = csv.DictReader(file)

    scores = []
    top_score = ""

    for row in reader:
        name = row["name"]
        score = int(row["score"])

        scores.append(score)

        if score > (int(top_score) if top_score else 0):
            top_score = score
            first_name = name

average = sum(scores) / len(scores)

print("Average:", average)
print("Top Student:", first_name)



#Tamrin2

values = ["10", "abc", "25", "", "7"]

total = 0

with open("errors_session05.log", "w") as file:
    for value in values:
        try:
            number = int(value)
            total += number

        except ValueError:
            file.write(repr(value) + "\n")

print("Total:", total)



#Tamrin3


from helpers_session05 import calc,clean

print(calc(10, 5, '+'))
print(clean([" Ali ", "Sara", "", "Ali", " Reza "]))
