# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
food = 0
transport = 0
utilities = 0
i=0
w1=0
w2=0
w3=0
w4=0
for i in range(len(monthly_expenses)):
    food += monthly_expenses[i][0]
    transport +=monthly_expenses[i][1]
    utilities += monthly_expenses[i][2]
for j in range(len(monthly_expenses[1])):   
    w1+= monthly_expenses[0][j]
    w2+= monthly_expenses[1][j]
    w3+= monthly_expenses[2][j]
    w4+= monthly_expenses[3][j]
    # Print expenses
ttl = w1 + w2 + w3 + w4
print('MONTHLY EXPENSES')
print('----------------')
print('Food:',food)
print('Transport:',transport)
print('Utilities:',utilities)
print('Week 1:' , w1)
print('Week 2:',w2)
print('Week 3:',w3)
print('Week 4:',w4)
print('---------------')
print('TOTAL:',ttl)
