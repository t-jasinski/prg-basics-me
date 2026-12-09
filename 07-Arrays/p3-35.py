arr = [[1,2,3],[4,5,6],[7,8,9]]
for row in arr:
    print()
    for val in row:
        print(val, end=" ")
print()


def transpose_matrix(arr):
    n = []
    for i in range(len(arr)):
        row = []       #wiersze
        for j in range(len(arr[i])): #wartosci + kolumnby
            row.append(arr[j][i])
        n.append(row)
    return n
arr2 = transpose_matrix(arr)

for row in arr2:
    print()
    for val in row:
        print(val, end=" ")
print()