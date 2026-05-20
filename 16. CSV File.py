import csv

data = [
    ['name', 'age'],
    ['John','25'],
    ['Sarah','30']
]
# with open('ages.csv', 'w', newline='') as file:
#     writer = csv.writer(file)
#     write_data = writer.writerows(data)
#     print(file)
with open('ages.csv') as file:
    rows = file.read()
    print(rows)
# name,age
# John,25
# Sarah,30