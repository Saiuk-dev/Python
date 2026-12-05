doubles = []
for i in range(1,11):
    doubles.append(i * 2)

print(doubles)

d1 = [i*2 for i in range(1,11)]
print(d1)

fruits = [i.upper() for i in ["apple","banana","kishmish","guava"]]
print(fruits)

numbers =  [-1,-2,2,5,-2,4,-6,-8]
positve = [i for i in numbers if i>0]
negative = [i for i in numbers if i<0]
print(positve)
print(negative)