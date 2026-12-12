import csv

employees = [
    ["Name", "Age", "Job"],
    ["Spongebob", 30, "Cook"],
    ["Patrick", 28, "Engineer"],
    ["Squidward", 35, "Artist"]
]

file_path = "employees.csv"

with open(file_path, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerows(employees)

    print("CSV file created successfully!")