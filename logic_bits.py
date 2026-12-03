
# --------------------------------
# Part 1: Logical Operators
# --------------------------------

# Ask the user for two boolean inputs
value1 = input("Enter the first boolean value (True/False): ").strip().lower() == "true"
value2 = input("Enter the second boolean value (True/False): ").strip().lower() == "true"

# Display the logical operator results
print("\nLogical Operators:")
print("AND:", value1 and value2)
print("OR:", value1 or value2)
print("NOT first value:", not value1)
print("NOT second value:", not value2)


# --------------------------------
# Part 2: Bitwise Operators
# --------------------------------

# Define two small integers
a = 5
b = 3

print("\nBitwise Operators:")
print("First number:", a, "Binary:", bin(a))
print("Second number:", b, "Binary:", bin(b))

# Perform bitwise operations
print("\nAND (&):", bin(a & b))
print("OR (|):", bin(a | b))
print("XOR (^):", bin(a ^ b))
print("NOT (~) first number:", bin(~a))
print("Left Shift (<<):", bin(a << 1))
print("Right Shift (>>):", bin(a >> 1))
