
def comma_code(items):
    if len(items) == 0:
        return ""

    if len(items) == 1:
        return str(items[0])

    if len(items) == 2:
        return ' and '.join(map(str, items))

    return ', '.join(map(str, items[:-1])) + ', and ' + str(items[-1])


spam = ['apples', 'bananas', 'tofu', 'cats']

print(comma_code(spam))
