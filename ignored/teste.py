import csv

with open("clubs.csv", "r") as file:
    clubs = csv.DictReader(file)

    for row in clubs:
        print(row)