import csv

name = input('Enter name: ')
score = input('Enter score: ')
new_data = [name, score]


with open('test_scores.csv', 'a', newline='') as file:
    writer = csv.writer(file)
    write_data = writer.writerow(new_data)
    print(write_data)