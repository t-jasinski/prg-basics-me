prod_price = {
'Laptop': 15,
'Desktop PC': 10,
'Monitor': 25,
'Keyboard': 50,
'Mouse': 60,
'External Hard Drive': 30,
'Printer': 12,
'Router': 20,
'USB Flash Drive': 100,
'Graphics Card': 8
}
total_items = 0
for prod, quan in prod_price.items():
    print(f"Type: {prod} , Numerous: {quan}")
    total_items+=int(quan)
print(f"Total items: {total_items}")