def count_words(filename):
    with open(filename) as file:
        file_length = file.read()
        word_count = file_length.split()
        len_word_count = len(word_count)
        expected_output = f'Word Count: {len_word_count}'
    return expected_output
print(count_words('count_words.txt'))

# 3. Count Words
# Read a text file and count how many words exist in the file.
# Example Output:
# Word Count: 42