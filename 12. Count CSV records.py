import csv


with open('guns.csv') as file:
    file_path = csv.reader(file)
    header = next(file_path)
    guns = [row for row in file_path]
    rows = list(guns)
    print(len(rows))