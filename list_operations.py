
# 1. Create a list of at least 5 integers
numbers = [45, 12, 89, 23, 56, 34]

# 2. Print the original list
print("Original list:", numbers)

# 3. Use sorted() to print a sorted version without changing the original
sorted_numbers = sorted(numbers)
print("Sorted list using sorted():", sorted_numbers)

# Print original list again to show it was not modified
print("Original list remains unchanged:", numbers)

# 4. Use .sort() to sort the original list in place
numbers.sort()
print("List after using sort():", numbers)

# 5. Add a new element using append()
numbers.append(75)
print("List after adding 75:", numbers)

# 6. Remove an element by value
numbers.remove(45)
print("List after removing 45:", numbers)

# 7. Reverse the list
numbers.reverse()
print("Reversed list:", numbers)
