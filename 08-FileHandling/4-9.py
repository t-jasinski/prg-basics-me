import csv

with open('it_company.csv', 'r', newline='',encoding='utf-8') as file:
    reader = csv.DictReader(file)

    print('GRAPHIC DESIGNERS')
    print('=================')

    for row in reader:
        if row['Job Title'] == 'Graphic Designer':
            print(row['First Name'] + ' ' + row['Last Name'] + ',' + row['Email'])