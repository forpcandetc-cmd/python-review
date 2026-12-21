#Tamrin 1

def calc(a, b, op):
    op = op.lower()
    if op == '+':
        return a+b
    elif op == '-':
        return a-b
    elif op == '/':
        if b == 0 :
            return 'Bar Sefr Nmishe'
        else :
            return a/b
    elif op == '*':
        return a*b
    else:
        return 'Op Eshtbah Vared Shd'

print(calc(10, 5, '+'))
print(calc(10, 5, '-'))
print(calc(10, 5, '/'))
print(calc(10, 5, '*'))
print(calc(10, 0, '/'))
print(calc(10, 5, 'X'))


#Tamrin 2


def clean(items):
    s = []
    for item in items:
        item = item.strip()
        if item != '':
            if item not in s:
                s.append(item)
            
    return s

print(clean([" Ali ", "Sara", "", "Ali", " Reza "]))


#Tamrin 3

words = ["python", "go", "javascript", "c", "rust"]

new_words = sorted(words, key=lambda x: len(x))
print(new_words)


