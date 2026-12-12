import json

product = {}

# read product data from keyboard
product["name"] = input("Product name: ")
product["price"] = float(input("Product price: "))
product["paid"] = input("Paid (yes/no): ").lower() == "yes"

# save product data to json file
with open("product.json", "w") as file:
    json.dump(product, file, indent=4)