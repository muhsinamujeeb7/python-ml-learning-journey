
# Function without parameters
def greet():
    print("Welcome to Python!")

greet()


# Function with parameters
def greet_user(name):
    print("Hello", name)

greet_user("Muhsina")


# Function with return value
def add(a, b):
    return a + b

result = add(10, 20)
print("Sum:", result)


# Keyword arguments
def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(age=20, name="Muhsina")


# Local and global variables
x = 100

def display():
    y = 50
    print("Global:", x)
    print("Local:", y)

display()
