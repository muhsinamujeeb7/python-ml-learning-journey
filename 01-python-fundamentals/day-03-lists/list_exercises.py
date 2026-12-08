# Exercise 1: Create a list of five numbers
numbers = [10, 20, 30, 40, 50]

# Print the first and last elements
print(numbers[0])
print(numbers[-1])

# Exercise 2: Find the sum of list elements
total = 0

for number in numbers:
    total += number

print("Sum:", total)

# Exercise 3: Find the largest number
print("Maximum:", max(numbers))

# Exercise 4: Find the smallest number
print("Minimum:", min(numbers))

# Exercise 5: Count even numbers
count = 0

for number in numbers:
    if number % 2 == 0:
        count += 1

print("Even numbers:", count)

# Exercise 6: Check whether an item exists
fruits = ['apple', 'banana', 'orange']

if 'banana' in fruits:
    print("Banana found")
else:
    print("Banana not found")

# Exercise 7: Reverse a list
numbers.reverse()
print("Reversed:", numbers)

# Exercise 8: Remove duplicates
values = [1, 2, 2, 3, 3, 4, 5]

unique_values = []

for value in values:
    if value not in unique_values:
        unique_values.append(value)

print("Without duplicates:", unique_values)

# Exercise 9: Sort a list
marks = [45, 90, 67, 32, 85]
marks.sort()

print("Sorted marks:", marks)

# Exercise 10: Find the second largest number
numbers = [10, 50, 30, 80, 60]

unique_numbers = sorted(set(numbers))
print("Second largest:", unique_numbers[-2])
