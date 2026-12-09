import re

# file name with shopping report
email_file = 'report.txt'

# read the content of email
with open(email_file, 'r', encoding='utf-8') as file:
    email = file.read()

# regular expression pattern
pattern = r'\d+'

# extract numbers from email
amounts = re.findall(pattern, email)

# calculate the total purchases
total = 0

for amount in amounts:
    total += float(amount)

# print result
print('Total value of purchases:', total, '€')