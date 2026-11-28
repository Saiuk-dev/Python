dict1 = {'a': 10, 'b': 20, 'c': 30}
dict2 = {'b': 50, 'c': 60, 'd': 70}
common = []

for i in dict1:
    if i in dict2:
        common.append(i)

print("Common keys: ",common)