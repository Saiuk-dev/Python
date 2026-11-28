marks = {
    'Amit': 85,
    'Rahul': 92,
    'Sneha': 78,
    'Sai': 95
}

sorted_dict = dict(sorted(marks.items(), key=lambda x:x[1]))

print(sorted_dict)