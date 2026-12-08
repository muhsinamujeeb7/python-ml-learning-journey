def comma_code(items):
    if len(items) == 0:
        return ""

    if len(items) == 1:
        return str(items[0])

    return ', '.join(items[:-1]) + ' and ' + str(items[-1])


spam = ['apples', 'bananas', 'tofu', 'cats']

print(comma_code(spam))

# Testing different cases
print(comma_code([]))
print(comma_code(['apple']))
print(comma_code(['apple', 'orange']))
