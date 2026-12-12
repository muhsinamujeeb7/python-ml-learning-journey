
message = 'It was a bright cold day in April'
count = {}

for character in message:
    count.setdefault(character, 0)
    count[character] += 1

print("Character frequencies:")

for character, frequency in count.items():
    print(repr(character), ":", frequency)
