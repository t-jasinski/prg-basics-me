t = (10,20,30,40,50,60,70)
print("Tuple: ")
for item in t:
    print(item)

print("Reverse order: ")
rev = ()
for i in t:
    rev = (i,) + rev
print(rev) 