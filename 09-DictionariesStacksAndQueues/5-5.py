paragraph = "cat dog mouse cat rat cat mouse"
dictionary = {}
paragraph_split = paragraph.split()
for word in paragraph_split:
    if len(dictionary)==0:
        dictionary[word] = 1
    else:
        if word in dictionary:
            dictionary[word] +=1
        else:
            dictionary[word] = 1
for key, value in dictionary.items():
    print(key , value)