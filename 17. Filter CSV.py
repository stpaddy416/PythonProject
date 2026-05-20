import csv
with open('test_scores.csv') as file:
    reader = csv.reader(file)
    header = next(reader)
    for row in reader:
        if int(row[1]) > 80:
            print(row)










#Read a CSV file and print only rows where score is greater than 80.
