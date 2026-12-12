winter_semester = {
   "math":60,
   "programming":30,
   "history":15
}
total = 0
for subject in winter_semester:
    total+= int(winter_semester[subject])
print(total)