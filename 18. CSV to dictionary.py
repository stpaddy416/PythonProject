import csv


with open('test_scores.csv',) as file:
    dreader = csv.DictReader(file)
    scores_list = {row['name']: int(row['score']) for row in dreader}
print(scores_list)
