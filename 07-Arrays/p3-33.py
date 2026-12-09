arr = [[1, 2, 3, 4, 5],
       [6, 7, 8, 9, 10],
       [11, 12, 13, 14, 15]]
for row in arr:
    print()
    for int in row:
        print(int,end=" ")

for i in range(3):
    temp = arr[i][0]
    arr[i][0] = arr[i][4]
    arr[i][4] - arr[i][0]

for row in arr:
    print()
    for int in row:
        print(int,end=" ")
