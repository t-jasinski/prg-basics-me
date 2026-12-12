import json
# Read the contents of the json file
with open('voting,json', 'r') as file:
    votes = json.load(file)

# Vote for a person
person_name = input('Name of the person you are voting for:')

# Save voting data to json file
if person_name in votes:
    votes[person_name]+=1
else:
    votes[person_name]= 1

with open('voting.json', 'w') as file:
    json.dump(votes,file)

