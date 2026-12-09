shopping_list = 'shopping_list.txt'

def add_product(file_name,product_name):
    with open(file_name, 'a') as file:
        file.write(product_name + '\n')

product=""
while product!="0":
    product= input("enter product name (0stops): ")
    if product =="0":
        break
    else:
        add_product(shopping_list,product)