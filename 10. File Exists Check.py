import os

file_path = 'pets.txt'

if os.path.exists(file_path):
    print('File Found')
else:
    print('File Not Found')
