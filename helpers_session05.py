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
    

def clean(items):
    result = []
    for item in items:
        item = item.strip()
        if item and item not in result:
            result.append(item)
    return result
