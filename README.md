Instructions and Tasks
Part 1: Conditional Execution
Write a script grade_checker.py that:

Asks the user to input a numeric grade (0-100).
Uses an if-elif-else structure to convert the numeric grade to a letter grade based on a typical scale:
90-100: A
80-89: B
70-79: C
60-69: D
0-59: F
Prints the letter grade. For example: "Your grade is: B"
Includes a final message using a conditional expression (for example, if the grade is passing (A-C) congratulate the user, if it is a D or F, encourage them to try again).
Make sure to handle edge cases (like inputting 100 or 0) so that they fall into the correct letter grade. You can assume the user enters a valid number for this task.

Write a script even_sum.py that:

Uses a for loop to iterate through the numbers 1 to 50.
Calculates the sum of all even numbers in that range.
Prints the result as: "The sum of even numbers from 1 to 50 is X." (where X is the calculated sum).
Next, modify the script to perform the same task using a while loop instead of a for loop. You can include this in the same file or as a separate block of code within the file, and print the result again to verify it matches. Comment on whether both loop versions produce the same result and which approach you find clearer.

Part 2: Working with Lists
Write a script list_operations.py that:

Creates a list of at least 5 integers (you can choose them arbitrarily or ask the user to input numbers to populate the list).
Prints the original list.
Uses the built-in sorted() function to print a sorted version of the list without modifying the original list.
Uses the list’s .sort() method to sort the list in place, then prints the list to show it is now sorted.
Adds a new element to the list (append an integer), then prints the updated list.
Removes an element from the list (you can remove by value or index), then prints the list again.
Uses the reverse() method to reverse the list, then prints the reversed list.
Each step should be clearly separated and labeled in the output, for example by printing a message like "Original list:", "Sorted list:", etc.

Implement a simple bubble sort in a script bubble_sort_demo.py:

Use a list of unsorted integers (you can use a fixed example list like [64, 25, 12, 22, 11] or a list of random numbers).
Implement the bubble sort algorithm using nested loops:
Loop through the list elements, and for each element, loop through the list again comparing adjacent pairs.
Swap elements if they are in the wrong order.
Continue until the list is sorted.
Print the list at each pass of the outer loop to show the progress of the sorting.
Finally, print the sorted list.
This exercise will demonstrate understanding of loops and list indexing.

Note
In practice, you would use Python’s built-in sorting, but implementing bubble sort helps to better understand loops.

Part 3: Logic and Bitwise Operations
Create a short script logic_bits.py that:

Demonstrates the use of logical operators: for example, ask the user for two boolean inputs (True/False or 1/0) and show the results of and, or, and not on those inputs.
Demonstrates bitwise operators (&, |, ^, ~, <<, >>) on two small integers (for example, 5 and 3). Print the results in binary form using bin() to show what is happening at the bit level.
This task is for exploration and will not be heavily graded; it is to encourage you to play with these operators and see their effects.

Submission
Submit each script (grade_checker.py, even_sum.py, list_operations.py, bubble_sort_demo.py, and optionally logic_bits.py) via a link to a single GitHub repository containing all the files. Provide outputs for each where applicable (especially for the bubble sort, include the printed progress of sorting). Ensure your code is commented to explain key parts of your logic, especially for the bubble sort algorithm.

Output results:
grade_checker.py

Enter your numeric grade (0-100): 99
Your grade is: A
Congratulations! You passed!

Enter your numeric grade (0-100): 88
Your grade is: B
Congratulations! You passed!

Enter your numeric grade (0-100): 77
Your grade is: C
Congratulations! You passed!

Enter your numeric grade (0-100): 66
Your grade is: D
Keep trying! You can improve your grade!

Enter your numeric grade (0-100): 55
Your grade is: F
Keep trying! You can improve your grade!

even_sum.py

Using the for loop:
The sum of even numbers from 1 to 50 is 650 .

Using the while loop:
The sum of even numbers from 1 to 50 is 650 .

Both loops produce the same result!

I find the for loop clearer for this assignment because it automatically iterates through the numbers 1 to 50. The while loop requires manually initializing and incrementing the counter.

list_operations.py
Original list: [45, 12, 89, 23, 56, 34]
Sorted list using sorted(): [12, 23, 34, 45, 56, 89]
Original list remains unchanged: [45, 12, 89, 23, 56, 34]
List after using sort(): [12, 23, 34, 45, 56, 89]
List after adding 75: [12, 23, 34, 45, 56, 89, 75]
List after removing 45: [12, 23, 34, 56, 89, 75]
Reversed list: [75, 89, 56, 34, 23, 12]

bubble_sort_demo.py
Original list: [64, 25, 12, 22, 11]
After pass 1 : [25, 12, 22, 11, 64]
After pass 2 : [12, 22, 11, 25, 64]
After pass 3 : [12, 11, 22, 25, 64]
After pass 4 : [11, 12, 22, 25, 64]
Final sorted list: [11, 12, 22, 25, 64]

logic_bits.py
Enter the second boolean value (True/False): False

Logical Operators:
AND: False
OR: True
NOT first value: False
NOT second value: True

Bitwise Operators:
First number: 5 Binary: 0b101
Second number: 3 Binary: 0b11

AND (&): 0b1
OR (|): 0b111
XOR (^): 0b110
NOT (~) first number: -0b110
Left Shift (<<): 0b1010
Right Shift (>>): 0b10

Using the numbers 5 and 3:
- 5 in binary = 101
- 3 in binary = 011