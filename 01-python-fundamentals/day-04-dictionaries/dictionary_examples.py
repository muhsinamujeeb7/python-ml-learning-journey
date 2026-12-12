# 1. Creating a dictionary
my_cat = {
    'size': 'fat',
    'color': 'gray',
    'age': 17
}

print("Cat color:", my_cat['color'])

# 2. Adding and updating values
my_cat['name'] = 'Zophie'
my_cat['age'] = 8

# 3. Dictionary methods
print("\nKeys:", list(my_cat.keys()))
print("Values:", list(my_cat.values()))
print("Items:", list(my_cat.items()))

# 4. Iterating through a dictionary
for key, value in my_cat.items():
    print(key, ":", value)

# 5. Checking key existence
print("\n'name' exists:", 'name' in my_cat)
print("'black' exists:", 'black' in my_cat.values())

# 6. Using get()
print("Height:", my_cat.get('height', 'Not available'))

# 7. Using setdefault()
my_cat.setdefault('color', 'black')
my_cat.setdefault('species', 'cat')

print("\nUpdated dictionary:", my_cat)

# 8. Deleting an item
del my_cat['species']

print("After deletion:", my_cat)

# 9. Nested dictionary
student = {
    'name': 'Muhsina',
    'marks': {
        'Python': 90,
        'DBMS': 85
    }
}

print("\nPython mark:", student['marks']['Python'])
