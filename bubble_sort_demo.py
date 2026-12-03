
# Create an unsorted list of integers
numbers = [64, 25, 12, 22, 11]

print("Original list:", numbers)

# Bubble Sort algorithm
n = len(numbers)

# Outer loop controls the number of passes
for i in range(n - 1):

    # Inner loop compares adjacent elements
    for j in range(n - 1 - i):

        # Swap elements if they are in the wrong order
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

    # Print the list after each pass
    print("After pass", i + 1, ":", numbers)

# Print the final sorted list
print("Final sorted list:", numbers)
