
provinces = {}
cars = {}

# Read province.csv
with open('province.csv', 'r', encoding='utf-8') as file:
    next(file)  # skip header

    for line in file:
        letter, province = line.strip().split(',')
        provinces[letter] = province
        cars[province] = 0

# Read vehicle.txt
with open('vehicle.txt', 'r', encoding='utf-8') as file:
    for line in file:
        registration = line.strip()
        first_letter = registration[0]

        if first_letter in provinces:
            province = provinces[first_letter]
            cars[province] += 1

# Print results
for key, value in cars.items():
    print(key, value)
