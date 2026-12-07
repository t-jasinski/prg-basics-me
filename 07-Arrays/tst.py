test_results = [False, True, False, True, True]

correct = 0
for answer in test_results:
    if answer == True:
        correct += 1

incorrect = len(test_results) - correct
percentage = correct / len(test_results) * 100
print(correct)
print(incorrect)
print(percentage)