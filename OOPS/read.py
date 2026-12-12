#reading files (.txt,.csv,.json)
import json
import csv
file_path = "employees.csv"

with open(file_path,"r") as file:
    content = csv.reader(file)
    for i in content:
        print(i)