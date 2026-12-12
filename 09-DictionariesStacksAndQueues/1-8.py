price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

value= 0
value_a_d = 0
for cloth, price in price_list.items():
    print(f"Cloth type: {cloth},  Price: {price}")
    value+= int(price)
print(f"Total value: {value} $")

for cloth in price_list:
    price_list[cloth] = round(int(price_list[cloth]) * 0.9, 2) 

for cloth, price in price_list.items():
    print(f"Cloth type: {cloth},  Price: {price}")
    value_a_d+=int(price)
print(f"After discount: {value_a_d} $")