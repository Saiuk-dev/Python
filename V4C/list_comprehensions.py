squares = []

for i in range(1,6):
    squares.append(i*i)
print(squares)

shapes = [i*i for i in range(1,6)]
print(shapes)

numbers = [1, 2, 3, 4, 5, 6]
evens = [x for x in numbers if x % 2 == 0]
print(evens)