def upper_format(filename):
    with open(filename) as file:
        read_file = file.read()
    words = read_file.split()
    max_len = max(words, key=len)
    return f'Longest Word: {max_len}'
print(upper_format('count_words.txt'))

# 6. Find Longest Word


# Read all words from a file and output the longest word.
# Example Output:
# Longest Word: encyclopedia