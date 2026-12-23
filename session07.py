# Tamrin 1
import time
from functools import wraps
def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f"Execution time: {end - start:.6f} seconds")
        return result
    return wrapper

@timer
def calculate_sum():
    total = sum(range(1, 1_000_001))
    return f"Total: {total}"

print(calculate_sum())


# Tamrin 2

from pathlib import Path

path = Path("sample.txt")

def read_lines(path):
    with open(path, 'r', encoding='utf-8') as f:
        for index, line in enumerate(f,start=1):
            yield f"{index}: {line.strip()}"

for line in read_lines(path):
    print(line)




# Tamrin 3

even_squares = (x*x for x in range(1,21) if x % 2 == 0)
print(sum(even_squares))
