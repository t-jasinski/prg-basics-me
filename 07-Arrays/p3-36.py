
def convert_2d_to_1d(m):
    n = []

    for i in range(len(m)):
        for j in range(len(m[i])):
            n.append(m[i][j])

    return n


arr = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]

print(convert_2d_to_1d(arr))
