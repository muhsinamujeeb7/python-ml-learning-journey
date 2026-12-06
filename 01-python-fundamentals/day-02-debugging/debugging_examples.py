# Exercise 1: Syntax error
# Task: Fix the syntax so the function runs.
def greet(name):
    print("Hello", name)

# Exercise 2: Name error
# Task: Correct the variable name.
def calculate_total():
    price = 100
    quantity = 3
    total = price * quantity
    print("Total:", totl)

# Exercise 3: Type error
# Task: Convert the input to the correct type before adding.
def add_user_numbers():
    first = input("Enter the first number: ")
    second = input("Enter the second number: ")
    print("Sum:", first + second)


# Exercise 4: Logic error
# Task: The function should return the average of two numbers.
def average(a, b):
    return a + b / 2


# Exercise 5: Index error
# Task: Fix the list access so the last item is displayed.
def show_last_item():
    fruits = ["apple", "banana", "mango"]
    print("Last fruit:", fruits[3])


# Exercise 6: Infinite loop
# Task: Correct the loop so it prints 1 through 5 and then stops.
def count_to_five():
    number = 1
    while number <= 5:
        print(number)


# Exercise 7: Exception handling
# Task: Handle invalid input and division by zero.
def safe_division():
    try:
        numerator = int(input("Enter numerator: "))
        denominator = int(input("Enter denominator: "))
        print("Result:", numerator / denominator)
    except ValueError:
        print("Please enter valid integers.")


# Exercise 8: Debug the complete function
# Task: This function should count how many even numbers are in a list.
def count_even_numbers(numbers):
    count = 0
    for number in numbers:
        if number % 2 == 1:
            count =+ 1
    return count




