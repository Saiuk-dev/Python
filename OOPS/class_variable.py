class student:

    class_year = 2027
    def __init__(self,name,age):
        self.name = name
        self.age = age

student1 = student("Sai",21)
print(student1.name)
print(student1.age)
print(student1.class_year)