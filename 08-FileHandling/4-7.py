import re
word = input("Enter word: ")
regex = r'[aeiouAEIOU]'
vowels = re.findall(regex,word)
print(len(vowels))