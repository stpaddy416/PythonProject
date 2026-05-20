import statistics
from pydoc import stripid


def average_int(filename):
    with open(filename) as file:
        numbers = [int(number.strip()) for number in file]
    average = sum(numbers) / len(numbers)
    return average
print(average_int('average_integer.txt'))






# A file contains one integer per line. Read the file and output the average.
# Example Output:
# Average: 14.5