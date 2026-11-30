arr1 = [4, 36, 12, 28, 9, 44, 5]
arr2 = [5, 1, 36]
k = 0
for i in arr1:
  if i not in arr2:
    print(i)
  k += 1