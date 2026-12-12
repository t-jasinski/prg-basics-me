person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions"],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999"}
}
person["married"] = False
person['surname'] = "Nowak"
person['gender'] = "Male"
person["hobby"].append("ski")
person['phone']['work'] = "313131444"
print(person["name"])
print(person["hobby"][0], person["hobby"][1])
for key,value in person.items():
    print(f"{key}:{value}")
