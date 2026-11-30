words_1 = ["water","book","sky"]
words_2 = ["water","book","sky"]
bools_1 = [True,False]
bools_2 = [True,False,True]
numbers_1 = [5,3,1]
numbers_2 = [5,3,1]
numbers_3 = [3,2,1]
numbers_4 = [3,2]

def compare(array1, array2):
    result = "arrays are diffrent"
    if len(array1)==len(array2):
        for i in range(len(array1)):
            if array1[i] == array2[i]:
                result = "arrays are same"
            else:
                result = "arrays are diffrent"
    return result
print(compare(numbers_3, numbers_4))
