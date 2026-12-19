#Tamrin 1
nums = [13,40,7,22,15,8,3]
evens = [num for num in nums if num % 2 == 0]
morabae_fard = [num ** 2 for num in nums if num % 2 != 0]
print(f'evens is {evens} , morabae fard is : {morabae_fard}')

#Tamrin2

names = ["Ali","sara",'reza']
scores = [17,9,14]
dict_copmp = {name : score for name,score in zip(names,scores) if score >=10}
print(dict_copmp)

#Tamrin3
s = input('Ye Chizi Bnvis : ').split()
my_dict = {}
for word in s:
    if word in my_dict:
        my_dict[word] += 1
    else:
        my_dict[word] = 1

print(my_dict)


# from collections import Counter

# s = input('Ye Chizi Bnvis : ').split()

# print(Counter(s))