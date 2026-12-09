file_name = input("Enter file name: ")

with open(file_name , 'r' , encoding='utf-8') as file:
    content = file.read()

lines = len(content.splitlines())
char = len(content)
words = len(content.split())

print(lines)
print(char)
print(words)