# Tamrin 1

def calc(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '/':
        if b == 0:
            return None
        return a / b
    elif op == '*':
        return a * b
    else:
        return None

print(calc(10, 5, '+'))
print(calc(10, 5, '-'))
print(calc(10, 5, '/'))
print(calc(10, 5, '*'))
print(calc(10, 0, '/'))
print(calc(10, 5, 'X'))


# Tamrin 2

def clean(items):
    result = []
    for item in items:
        item = item.strip()
        if item and item not in result:
            result.append(item)
    return result

print(clean([" Ali ", "Sara", "", "Ali", " Reza "]))


# Tamrin 3

words = ["python", "go", "javascript", "c", "rust"]

new_words = sorted(words, key=len)
print(new_words)
