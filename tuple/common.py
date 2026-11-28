tuple1 = (1, 2, 3, 4, 5)
tuple2 = (3, 4, 5, 6, 7)

result = []

for i in tuple1:
    if i in tuple2 and i not in result:
        result.append(i)

print(tuple(result))