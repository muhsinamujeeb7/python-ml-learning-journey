# 1. Creating lists
animals = ['cat', 'dog', 'rabbit']
numbers = [10, 20, 30, 40]
mixed = ['hello', 25, True, None]

print("Animals:", animals)
print("Mixed list:", mixed)

# 2. Indexing
print("\nIndexing:")
print(animals[0])
print(animals[-1])

# 3. Slicing
print("\nSlicing:")
print(numbers[1:3])
print(numbers[:2])
print(numbers[2:])

# 4. Updating list items
animals[1] = 'lion'
print("\nUpdated list:", animals)

# 5. List length
print("Length:", len(animals))

# 6. Adding items
animals.append('elephant')
animals.insert(1, 'tiger')
print("\nAfter adding:", animals)

# 7. Removing items
animals.remove('lion')
del animals[0]
print("After removing:", animals)

# 8. Concatenation and replication
list1 = [1, 2, 3]
list2 = [4, 5, 6]

print("\nConcatenation:", list1 + list2)
print("Replication:", list1 * 2)

# 9. Iterating through a list
print("\nFor loop:")
for animal in animals:
    print(animal)

# 10. Using range(len())
print("\nUsing range(len()):")
for i in range(len(animals)):
    print(i, animals[i])

# 11. Using enumerate()
print("\nUsing enumerate():")
for index, item in enumerate(animals):
    print(index, item)

# 12. Membership operators
print("\nMembership:")
print('cat' in animals)
print('dog' not in animals)

# 13. List methods
values = [5, 2, 8, 1, 3]

print("\nIndex:", values.index(8))

values.sort()
print("Sorted:", values)

values.reverse()
print("Reversed:", values)

# 14. Augmented assignment
values += [10, 20]
print("\nAfter +=:", values)

# 15. Tuple unpacking
cat = ['fat', 'gray', 'loud']
size, color, sound = cat

print("\nTuple unpacking:")
print(size, color, sound)

# 16. Tuples
coordinates = (10, 20, 30)
print("\nTuple:", coordinates)

# 17. Type conversion
print("List to tuple:", tuple(numbers))
print("Tuple to list:", list(coordinates))

# 18. References
spam = [1, 2, 3]
eggs = spam

eggs[0] = 100

print("\nReferences:")
print("spam:", spam)
print("eggs:", eggs)

# 19. Shallow copy
import copy

original = ['A', 'B', 'C']
duplicate = copy.copy(original)

duplicate[0] = 'X'

print("\nShallow copy:")
print("Original:", original)
print("Duplicate:", duplicate)

# 20. Deep copy
original = [[1, 2], [3, 4]]
duplicate = copy.deepcopy(original)

duplicate[0][0] = 99

print("\nDeep copy:")
print("Original:", original)
print("Duplicate:", duplicate)
