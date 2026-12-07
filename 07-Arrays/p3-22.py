import random
def rand_elem(array):
    x = random.randint(0,len(array)-1)
    return array[x]

arr = [1,2,3,4,5,6,7,8,8,9]
for i in range(5):    
    print(rand_elem(arr))