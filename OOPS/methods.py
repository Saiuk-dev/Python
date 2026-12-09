class student:

    #Class Variable 
    college = "MIT ADT"

    #Object 
    def __init__(self,name):
        self.name = name

    #Instance method
    def show_name(self):
        print(self.name)

    #Class Method
    @classmethod
    def show_college(cls):
        print(cls.college)

    #static method
    @staticmethod
    def welcome():
        print("Welcome to MIT ADT")

s1 = student("Sai")
s1.show_name()
student.show_college() #Class methods are called with class names 
student.welcome()
student.college