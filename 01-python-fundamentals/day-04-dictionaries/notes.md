## 1. What is a Dictionary?

A dictionary is a mutable data structure that stores data as key-value pairs.

```python
my_cat = {
    'size': 'fat',
    'color': 'gray',
    'age': 17
}

print(my_cat['color'])  # gray
```

- Keys identify the data.
- Values store the associated information.
- Dictionaries use curly braces `{}`.
- Values are accessed using their keys.

## 2. Dictionary vs List

| List | Dictionary |
|---|---|
| Uses indexes | Uses keys |
| Uses square brackets | Uses curly braces to create |
| Ordered sequence | Key-value mapping |
| Supports slicing | Does not support slicing |

## 3. Adding, Updating and Deleting Items

```python
student = {'name': 'Muhsina', 'age': 20}

# Adding
student['course'] = 'BTech CSE'

# Updating
student['age'] = 21

# Deleting
del student['course']
```

## 4. Dictionary Methods

### keys()
Returns all keys.

### values()
Returns all values.

### items()
Returns key-value pairs as tuples.

```python
data = {'color': 'red', 'age': 42}

print(data.keys())
print(data.values())
print(data.items())
```

### Iterating Through Dictionaries

```python
for key, value in data.items():
    print(key, value)
```

## 5. Checking Keys

The `in` operator checks whether a key exists.

```python
if 'color' in data:
    print('Key exists')
```

To check values:

```python
if 'red' in data.values():
    print('Value exists')
```

## 6. get() Method

Returns the value associated with a key. If the key doesn't exist, returns a default value.

```python
data = {'apples': 5, 'cups': 2}

print(data.get('apples', 0))
print(data.get('eggs', 0))
```

## 7. setdefault() Method

Adds a key with a default value only if it doesn't already exist.

```python
data = {'name': 'Pooka'}

data.setdefault('color', 'black')
print(data)
```

## 8. Character Counting

Using dictionaries to count occurrences of characters:

```python
message = 'hello'
count = {}

for character in message:
    count.setdefault(character, 0)
    count[character] += 1

print(count)
```

Output:

```text
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

## 9. Nested Dictionaries and Lists

Dictionaries can contain other dictionaries and lists.

```python
student = {
    'name': 'Muhsina',
    'subjects': ['Python', 'DBMS', 'Networks'],
    'marks': {'Python': 90, 'DBMS': 85}
}

print(student['subjects'][0])
print(student['marks']['DBMS'])
```

## 10. Chessboard Data Structure

A chessboard can be represented using a dictionary.

- Keys represent chessboard coordinates.
- Values represent chess pieces.
- Missing keys represent empty squares.

Example:

```python
board = {
    'a1': 'wR',
    'e2': 'wP',
    'h8': 'bR'
}
```

Piece representations:

| Code | Meaning |
|---|---|
| wP | White Pawn |
| bP | Black Pawn |
| wK | White King |
| bK | Black King |
| wQ | White Queen |
| bQ | Black Queen |
| wN | White Knight |
| bN | Black Knight |
| wB | White Bishop |
| bB | Black Bishop |
| wR | White Rook |
| bR | Black Rook |

### Important Concepts Used in the Chessboard Project

- Nested for loops
- Dictionary manipulation
- Boolean toggling
- String concatenation
- String formatting using `format()`
- List unpacking using `*`
- `copy.copy()`
- `sys.exit()`
- User input and `split()`

### Chessboard Commands

| Command | Operation |
|---|---|
| move e2 e4 | Move a piece |
| remove e2 | Remove a piece |
| set e2 wP | Place a piece |
| reset | Restore starting board |
| clear | Empty the board |
| fill wP | Fill all squares |
| quit | Exit the program |

## 11. Important Takeaways

1. Dictionaries store key-value pairs.
2. Keys must be unique and hashable.
3. `keys()`, `values()` and `items()` help access dictionary data.
4. `get()` prevents KeyError when a key is missing.
5. `setdefault()` creates a missing key with a default value.
6. Nested data structures help model complex information.
7. Dictionaries can represent real-world objects such as chessboards and inventories.
