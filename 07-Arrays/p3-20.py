arr1 = []
arr2 = []

arr = [7,9,2,4,5,6]
for i in arr:
    if i%2==0:
        arr1+=[i]
    if i%2!=0:
        arr2+=[i]
arr = arr1 + arr2
print(arr)