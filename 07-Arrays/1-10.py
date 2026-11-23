###
# Prints test statistics
#
test_results = [
   False, True, False, True, True,
   True, True, False, True, True,
   False, True, True, True, False
]

# calculates the number of test questions
question_number = len(test_results)
correct = 0
incorrect = 0
for i in range(question_number):
    if test_results[i-1] == True:
        correct+=1
    else:
        incorrect+=1
percentage = correct/question_number
print(question_number)
print(correct)
print(incorrect)
print(percentage)