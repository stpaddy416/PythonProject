def count_lines(filename):
    with open(filename) as file:
        lines_counted = len(file.readlines())

    return lines_counted




print(count_lines('count_lines.txt'))

# 2. Count Lines
# Accept a filename as input and output the total number of lines in the file.
# Example Output:
# Total Lines: 5