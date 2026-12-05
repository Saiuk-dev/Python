#positional arguments
def student(name,age):
    print(name,age)

student("Sai",19)

#keyword arguments
student(age=21,name="Saii")

#default arguments
def greet(name="Sudarshan"):
    print("Hello",name)

greet()
greet("saii")

#*args - any numbers of positional arguments into a Tuple
def add(*numbers):
    print(sum(numbers))

add(10,20,30,40,50,60,70,80,90)

#kwargs* - any no. of keyword argument into a disctionary 
def s1(**details):
    print(details)

s1(name="Sai", age=23, city="Pune")