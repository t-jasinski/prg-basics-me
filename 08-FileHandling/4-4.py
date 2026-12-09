# file name
file_name = 'it_company.csv'

# read the file
with open(file_name, 'r') as file:
    lines = file.readlines()

# display five lines at a time
i = 0

while i < len(lines):
    counter = 0

    while counter < 2 and i < len(lines):
        print(lines[i], end='')
        i += 1
        counter += 1

    if i < len(lines):
        input('\nPress Enter key...')