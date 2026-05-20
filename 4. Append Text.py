def append_sentence(filename):
    with open(filename, 'a') as file:
        end_stmt = file.write('This is how you write sentence with forty two words.\n')
    return end_stmt
print(append_sentence('count_words.txt'))


# 4. Append Text
# Accept a filename and a sentence from the user. Append the sentence to the end of the file on a new line.
#Output: This is how you write sentence with forty two words.

# 5. Uppercase File Output
# Read a file and print every line in uppercase.
