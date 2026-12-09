try:
    with open('car_park.txt') as file:
        content = file.read()
        print(content)
except Exception:
    print("No that file dumbass")