arr = [-15, 8, -31, 47, -2, 19]
maximum = arr[0]
for i in range(len(arr)):
    if arr[i] > maximum:
        maximum = arr[i]  #kolejnosc ma znaczenie wartosc(prawa) zmienna(lewa)
print(maximum)
summ = 0 
for j in arr:
    summ += j

print(summ/len(arr))

summ_2 = 0 
k=0
while k<len(arr):
    summ_2 += arr[k]
    k+=1
print(summ_2/len(arr))

