def identity_matrix(n):
    arr = []
    for i in range(n):
        row=[]
        for j in range(n):
            if j==i:
                row.append(1)
            else:
                row.append(0)
        arr.append(row)
    return arr
arr = identity_matrix(4)
for row in arr:
    print()
    for value in row:
        print(value, end=" ")