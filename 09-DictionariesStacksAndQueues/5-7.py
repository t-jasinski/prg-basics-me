hotels_in_Krakow = [
   {"name":"Sky","price":320.00},
   {"name":"Metropol","price":480.00},
   {"name":"New Port","price":420.00},
   {"name":"Aparthotel","price":390.00}
]

hotels_in_Sopot = [
   {"name":"Focus","price":510.00},
   {"name":"Aqua","price":345.00},
   {"name":"La Boutique","price":390.00},
   {"name":"Marina","price":410.00}
]

def hotel_list(hotels):
    hotel = []
    for hot in hotels:
        hotel.append(hot['name'])
    return hotel

def avg_price(hotels):
    total = 0
    for hotel in hotels:
        total += int(hotel['price'])
    avg = total / len(hotels)
    return avg


print(hotel_list(hotels_in_Krakow))
print(hotel_list(hotels_in_Sopot))
print(avg_price(hotels_in_Krakow))
print(avg_price(hotels_in_Sopot))