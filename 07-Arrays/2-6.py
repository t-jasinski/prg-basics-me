arr =[
   [0,0,0],
   [0,0,0],
   [0,0,0]
]
for j in range(len(arr)):
    print(arr[j])
print("")
for i in range(len(arr)):
    arr[i][i] = 1
for k in range(len(arr)):
    print(arr[k])