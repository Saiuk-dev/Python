numbers = ((1, 2), (3, 4), (5, 6))

result = []
r2 = []

for i in numbers:
    for j in i:
        result.append(j)

print(tuple(result))

for i in numbers:
    r2.extend(i)

print(tuple(r2))

print(tuple(sorted(r2)))