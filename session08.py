# Tamrin 1
import requests

try:
    response = requests.get("https://jsonplaceholder.typicode.com/users/3", timeout=10)
    response.raise_for_status()
    data = response.json()
    print(data["name"])
    print(data["email"])
    print(data["address"]["city"])
except requests.RequestException as e:
    print("Network error:", e)
#Tamrin2


import time
import asyncio
import httpx
from functools import wraps


def timer(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = await func(*args, **kwargs)

        end = time.perf_counter()
        print(f"Execution time: {end - start:.4f} seconds")

        return result

    return wrapper


# اجرای ترتیبی
@timer
async def sequential():
    async with httpx.AsyncClient() as client:
        for user_id in range(1, 6):
            response = await client.get(
                f"https://jsonplaceholder.typicode.com/users/{user_id}"
            )
            response.raise_for_status()
            user = response.json()
            print(user["name"])


# اجرای همزمان
@timer
async def concurrent():
    async with httpx.AsyncClient() as client:

        async def get_user(user_id):
            response = await client.get(
                f"https://jsonplaceholder.typicode.com/users/{user_id}"
            )
            response.raise_for_status()
            user = response.json()
            return user["name"]

        tasks = [
            get_user(user_id)
            for user_id in range(1, 6)
        ]

        results = await asyncio.gather(*tasks)

        for name in results:
            print(name)


async def main():
    print("\n--- Sequential ---")
    await sequential()

    print("\n--- Concurrent ---")
    await concurrent()


if __name__ == "__main__":
    asyncio.run(main())


#Tamrin 3

try :
    response = requests.get("https://jsonplaceholder.typicode.com/users/9999" ,timeout=10)
    response.raise_for_status()
except requests.RequestException as e:
    print("Request failed:", e)
    
