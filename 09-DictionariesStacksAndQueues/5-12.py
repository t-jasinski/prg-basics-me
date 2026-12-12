def reverse_string(text):
    stack = []

    # Push each character onto the stack
    for char in text:
        stack.append(char)

    # Pop characters to create reversed string
    reversed_text = ""

    while stack:
        reversed_text += stack.pop()

    return reversed_text


# Get text from keyboard
user_text = input("Enter text to reverse: ")

# Reverse text
result = reverse_string(user_text)

print("Reversed text:", result)