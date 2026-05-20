import csv
import statistics

with open('report.csv') as file:

    reader = csv.reader(file)
    header = next(reader)

    # Create the list of salaries to calculate math later
    salaries = []

    top_salary = -1
    top_employee = ''

    # Loop through the data exactly once
    for row in reader:
        salary = int(row[2].strip())
        salaries.append(salary)  # save for mean and sum

        # Check for highest paid employee
        if salary > top_salary:
            top_salary = salary
            top_employee = row[0]

    # Calculate statistics after the single loop finishes
    average_salary = statistics.mean(salaries)
    total_salary = sum(salaries)

    print(f'Average salary: {average_salary}')
    print(f'Total Salary: {total_salary}')
    print(f'Top Paid Employee: {top_employee} (${top_salary})')

# with open('report.txt', 'w') as out_file:
#     avg_salary = out_file.write(f'Average salary: {average_salary}\n')
#     top_salary = out_file.write(f'Total Salary: {total_salary}\n')
#     top_emp = out_file.write(f'Top Paid Employee: {top_employee} (${top_salary})\n')
with open('report.txt') as in_file:
    reader = in_file.read()
    print(reader)