import csv

with open('guns.csv') as file:
    file_path = csv.DictReader(file)
    for row in file_path:
        print(row)