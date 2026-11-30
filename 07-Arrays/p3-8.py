arr = [2,6,4,9,7]
def star(n):
    print("*" * n)
for i in range(len(arr)):
    print(arr[i], end=": ")
    star(arr[i])