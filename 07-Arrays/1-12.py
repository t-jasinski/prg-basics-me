categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]
i=0
ind = 0
maxi = expenses[i]
for i in range(len(expenses)):
    if expenses[i-1] < expenses[i]:
        maxi = expenses[i]
        ind = i
print(maxi,ind)
print(categories[ind])