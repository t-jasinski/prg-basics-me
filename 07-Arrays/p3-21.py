
def f(arr1,arr2):
    if len(arr1)!=len(arr2):
        result = False
        return result

    arr1 = sorted(arr1)
    arr2 = sorted(arr2)

    j=0
    result = True

    for i in arr1:
        if i == arr2[j]:
            j+=1
        else:
            result = False
            break

    return result

arr1 = [1,2,3,4]
arr2 = [1,3,4,2]
print(f(arr1,arr2))
