import random

arr1 = [3,7,1,0,4]
arr2 = [[2,3],[7,1],[0,4]]
arr3 = [7 for i in range(5)]
arr4 = [i for i in range(1,10)]
arr5 = [i*2 for i in range(1,10)]
arr6 = [random.randint(1,20) for i in range(10)]
arr7 = [[] for i in range(5)]
arr8 = [[1 for i in range(2)] for j in range(4)]
arr9 = [[random.randint(1,20) for i in range(3)] for j in range(5)]
arr10 = [4,0,3]
arr11 = [0 for i in range (15)]
arr12 = [i for i in range(1,31)]
arr13 = [random.randint(0,1) for i in range (20)]
arr14 = [[False for i in range(2)] for j in range(5)]
print("1",arr1)
print("2",arr2)
print("3",arr3)
print("4",arr4)
print("5",arr5)
print("6",arr6)
print("7",arr7)
print("8",arr8)
print("9",arr9)
print("10",arr10)
print("11",arr11)
print("12",arr12)
print("13",arr13)
for i in arr14:
    for j in i:
        print(j, end=" ")
    print()