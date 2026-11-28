text = "Jai hanuman , jai bajrangbali , jai shree ram"
frequency = {}

for i in text:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1

max_char = max(frequency, key=frequency.get)
print(max_char)
print(frequency[max_char])