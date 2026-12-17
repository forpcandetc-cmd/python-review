# Tamrin 1
num1 = float(input('Adad 1 Ro Bde :'))
num2 = float(input('Adad 2 Ro Bde :'))
opt = input('Amalgar Ro Bde :')

if opt == '+' :
    print(f"Natije 2ta adadet mishe {num1+num2}")
elif opt == "-" :
    print(f"Natije 2ta adadet mishe {num1-num2}")
elif opt == "*" :
    print(f"Natije 2ta adadet mishe {num1*num2}")
elif opt == "/":
    if num2 == 0:
        print("Taghsim bar 0 Emkanpazir Nist")
    else:
        print(f"Natije 2ta adadet mishe {num1 / num2}")
else:
    print('Amalgari Yaft Nshd')


# Tamrin 2

c = float(input("Dama Barhasb Cg Bde :"))
print(f'dama Bar Hasb Fh Hst : {c*9/5 + 32}')

k= float(input('kilometr bde meter bgir : '))
print(f'barhasb meter mishe : {k * 1000}')

# Tamrin 3

s = input('harchi mikhay bnvis :')
print(f'makosesh mishe :{s[::-1]}')
# shomareshgar = 0
# for x in s :
#     if x == 'i' :
#         shomareshgar += 1
# print(f'dakhel jomlat az i {shomareshgar} bod')

print(f'dakhel jomlat az i {s.count('i')} bod')




