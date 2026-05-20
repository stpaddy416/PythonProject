import statistics
import csv

with open('test_scores.csv') as file:
    reader = csv.reader(file)
    header = next(reader)
    numbers = [int(row[1].strip()) for row in reader]
    avg_score = statistics.mean(numbers)
    print(avg_score)