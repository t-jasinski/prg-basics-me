
with open('int.txt', 'w') as file:
    arr = [i+1 for i in range(100)]
    for char in arr:
        print(char, char**2, char**3)
        file.write(f"{char} {char**2} {char**3}\n")
