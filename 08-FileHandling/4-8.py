import re
file_name = 'files.txt'

with open(file_name, 'r' ,encoding='utf=8') as file:
    content = file.read()

regex = r'\.\w{4}$'
total = 0
for line in content.splitlines():
    if re.search(regex,line):
        print(line)
        total+=1
print(total)