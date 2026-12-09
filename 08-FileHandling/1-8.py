with open('pets.txt') as file:
    content = file.read()

file_separated = content.split()
words = 0
for word in file_separated:
    words+=1
print(words)