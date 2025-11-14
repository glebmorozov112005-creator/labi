


u = [8, 16, 24, 32, 40]


f4 = {8: 55, 16: 58, 24: 90, 32: 100, 40: 140}
f3 = {8: 39, 16: 53, 24: 80, 32: 120, 40: 145}
f2 = {8: 35, 16: 76, 24: 120, 32: 135, 40: 158}
f1 = {8: 32, 16: 68, 24: 115, 32: 134, 40: 147}


L1 = {}
for money in u:
    L1[money] = f4[money]


L2 = {}
for money in u:
    best = 0
    for x in u:
        if x <= money:
            val = f3[x] + L1[money - x]
            if val > best:
                best = val
    L2[money] = best


L3 = {}
for money in u:
    best = 0
    for x in u:
        if x <= money:
            val = f2[x] + L2[money - x]
            if val > best:
                best = val
    L3[money] = best


L4 = {}
for money in u:
    best = 0
    for x in u:
        if x <= money:
            val = f1[x] + L3[money - x]
            if val > best:
                best = val
    L4[money] = best


print("Результаты по шагам:")
print("L1:", L1)
print("L2:", L2)
print("L3:", L3)
print("L4:", L4)

print("\nМаксимальная прибыль при капитале 40 млн =", L4[40])
