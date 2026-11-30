def second_largest(array):
    largest = array[0]
    for item in array:
        if item> largest:
            largest = item
    second = None
    for item in array:
        if item != largest:
            if second is None or item > second:
                second = item
    return second
def minmax(array):
    largest = array[0]
    lowest = array[0]
    for item in array:
        if item > largest:
            largest = item
    for items in array:
        if items < lowest:
            lowest = items
    return largest, lowest
def median(array):
    lenght = len(array)
    med = array[lenght//2]
    return med
def string(array):
    line = ""
    for i in range(len(array)):
        line += str(array[i])
        return line