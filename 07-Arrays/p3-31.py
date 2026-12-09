arr = [[-38, 19],
        [5,40],
        [-7,11],
        [29,16]]
j=0
maxi = arr[j][0]
for i in range(len(arr)):
    for j in range(len(arr[i])):
        if arr[i][j] > maxi:
            maxi = arr[i][j]
            maxi_r = i
            maxi_c = j
print(maxi,maxi_r,maxi_c)