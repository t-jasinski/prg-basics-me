arr = [15, 38, 7, 23, 14]
def occurus(number,array):
    result = False
    for i in range(len(array)):
        if number == array[i]:
            result = True
    return result
print(occurus(23,arr))