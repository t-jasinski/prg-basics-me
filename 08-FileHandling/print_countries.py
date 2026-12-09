###
# Reads from file, line by line
#
with open('countries.txt', 'r') as file:
    n=1
    for line in file:
        print(n,line, end='')  # end='' prevents adding an extra newline
        n+=1