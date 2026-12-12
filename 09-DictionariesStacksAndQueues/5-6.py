basic_data = {
   "name":"Barbara",
   "age":21
}

advanced_data = {
   "status":"student",
   "married":False,
   "interest":["reading","swimming"]
}
contained = {}

contained.update(basic_data)
contained.update(advanced_data)

for key, value in contained.items():
    print(key, value)