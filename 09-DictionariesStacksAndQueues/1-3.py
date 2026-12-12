mobile = {
"OS":"ISO",
"BRADN": "APLE",
"COLOR" : "BLCK",

}
for key,value in mobile.items():
   print(f"{key} : {value}")

paragraph = 'cat dog mouse cat rat cat mouse'
counts = {}

for word in paragraph.split():
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

print(counts)
countries = [
    {'name': 'Poland', 'population': 38000000},
    {'name': 'Germany', 'population': 83200000},
    {'name': 'France', 'population': 67800000}
]
for country in countries:
    print(country['name'], country['population'])
emails = [
    'john@example.com',
    'jane@example.com',
    'john@example.com',
    'jerry@example.com',
    'jane@example.com'
]

unique_emails = set(emails)
print(unique_emails)
