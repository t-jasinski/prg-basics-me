# File names
employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'

# Position
job_title = 'Software Engineer'

with open(employees_file, 'r') as file:
    with open(position_file, 'w') as file1:
        for line in file:
            if job_title in line:
                file1.write(line)