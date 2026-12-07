person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions"],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999"}
}
person["married"] = False
person['surname'] = "nowak"
person['gender'] = "male"
person["hobby"].append("ski")
print(person["name"])
print(person["hobby"][0], person["hobby"][1])
for key,value in person.items():
    print(f"{key}:{value}")
