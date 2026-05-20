import csv

max_score = -1
top_scorer = ''

with open('test_scores.csv') as file:
    reader = csv.DictReader(file)
    for row in reader:
        score = int(row['score'])
        if score > max_score:
            max_score = score
            top_scorer = row['name']
    print(f'Highest Score: {top_scorer}')