def sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr)-1):
            if arr[j]> arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr

arr1= [32,12,23,56,7,2,1,98]

print(sort(arr1))
