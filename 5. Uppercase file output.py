def upper_format(filename):
    with open(filename) as file:
        upper_case = file.read()
    return upper_case.upper()
print(upper_format('count_words.txt'))

