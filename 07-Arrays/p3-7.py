names = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy","Daria"]
long = names[0]
for i in range(len(names)):
    if len(names[i]) < len(long):
        long = names[i]
print(long)