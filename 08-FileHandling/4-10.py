import csv

with open('clothing.csv', 'r' , encoding='utf-8') as file:
    content = csv.DictReader(file)  

    for row in content:
        if float(row["Price"]) < 60 and int(row["Stock_Quantity"]) < 40:
            print(row)
