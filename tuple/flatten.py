numbers = ((1, 2), (3, 4), (5, 6))

result = []

for i in numbers:
    for j in i:
        result.append(j)

print(tuple(result))