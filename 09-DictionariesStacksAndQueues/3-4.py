
import queue

while True:
    number = int(input("Enter a number (0 to stop): "))

    if number == 0:
        print("Program stopped.")
        break

    binary = queue.LifoQueue()

    while number > 0:
        binary.put(number % 2)
        number = number // 2

    print("Binary representation: ", end="")

    while not binary.empty():
        print(binary.get(), end="")

    print()
