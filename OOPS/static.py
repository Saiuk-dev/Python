class student:

    #Static method
    @staticmethod
    def college():
        print("MIT ADT UNIVERSITY")

    def __init__(self,name,age):
        self.name = name
        self.age = age

    #Instance method
    def display(self):
        print(self.name,self.age)

s1 = student("Sai",23)
s1.display()
student.college()