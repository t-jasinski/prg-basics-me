arr = [[7,3,7,9,0],
       [2,9,0,1,5],
       [3,8,6,4,7],
       [8,7,1,1,5]]
last_col = len(arr[0])
summ = 0
for i in range(len(arr)):
    summ+= arr[i][last_col-1]
print(summ)

