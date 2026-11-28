set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

union = set1.union(set2)
print(union)

intersection = set1.intersection(set2)
print(intersection)

differnce = set1.difference(set2)
d1 = set2.difference(set1)
print(differnce)
print(d1)

sd = set1.symmetric_difference(set2)
print(sd)

if set1.isdisjoint(set2):
    print("Sets are disjoint")
else:
    print("Sets are not disjoint")