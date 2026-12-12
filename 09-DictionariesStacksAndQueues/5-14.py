from collections import deque

queue = deque()
ticket = 1

while True:
    print("\n1. Add customer")
    print("2. Serve customer")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Customer name: ")
        queue.append((ticket, name))
        print("Your ticket:", ticket)
        ticket += 1

    elif choice == "2":
        if queue:
            print("Serving:", queue.popleft())
        else:
            print("Queue is empty")

    elif choice == "3":
        break