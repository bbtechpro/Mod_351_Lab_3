
# Calculate the sum of even numbers using a for loop

even_sum_for = 0

for number in range(1, 51):
    if number % 2 == 0:
        even_sum_for += number

print("Using for loop:")
print("The sum of even numbers from 1 to 50 is", even_sum_for, ".")


# Calculate the sum of even numbers using a while loop

even_sum_while = 0
number = 1

while number <= 50:
    if number % 2 == 0:
        even_sum_while += number
    number += 1

print("\nUsing while loop:")
print("The sum of even numbers from 1 to 50 is", even_sum_while, ".")


# Compare the results
if even_sum_for == even_sum_while:
    print("\nBoth loops produce the same result!")
else:
    print("\nThe loop results do not match.")
