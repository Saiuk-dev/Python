numbers = (10,20,30,40,50,60,20,30,40,50)
count = 0
print(len(numbers))
for i in numbers:
    count += 1

print(count)
print("MAx: ",max(numbers))
print("MIN: ", min(numbers))

#sum 
total = 0
for i in numbers:
    total += i
print("Total:" , total)

og = []

for i in numbers:
    if i not in og:
        og.append(i)

result = tuple(og)
print(result)