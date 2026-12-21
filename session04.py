#Tamrin 1

from collections import defaultdict

words = ["apple", "avocado", "banana", "berry", "cherry", "apricot"]

def group_by_first_letter(words):
    groups = defaultdict(list)
    for word in words:
        groups[word[0]].append(word)
    return dict(groups)

print(group_by_first_letter(words))

# words = ["apple", "avocado", "banana", "berry", "cherry", "apricot"]

# groups = {}

# for word in words:
#     key = word[0]
#     groups[key] = groups.get(key, [])
#     groups[key].append(word)

# print(groups)

# #Tamrin 2


def dedupe(items):
    result = []
    seen = set()

    for item in items:
        if item not in seen:
            result.append(item)
            seen.add(item)

    return result


print(dedupe([3, 1, 3, 2, 1, 4, 2]))



#Tamrin 3


shop = {
    "Ali": {"orders": [{"item": "book", "price": 100}, {"item": "pen", "price": 20}]},
    "Sara": {"orders": [{"item": "bag", "price": 250}]},
    "Reza": {"orders": []},
}

def total_spent(shop, name):
    total = 0
    customer = shop.get(name, {})
    orders = customer.get("orders", [])
    for order in orders :
        total += order.get("price",0)

    return total



print(total_spent(shop, "Ali"))
print(total_spent(shop, "Sara"))
print(total_spent(shop, "Reza"))
print(total_spent(shop, "Mohammad"))




