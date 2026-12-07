def f(arr1,arr2):
    if len(arr1)!=len(arr2):
        result = False
    for i in arr1:
        for j in arr1:
            if [i] == [j]:
                result = True
            else:
                result = False
    return result
arr1 = [1,2,3,4]
arr2 = [1,3,4,5]
print(f(arr1,arr2))
