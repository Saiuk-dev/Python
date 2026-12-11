def decorator(func):

    def wrapper(*args,**kwargs):
        print("Function Started")

        func()

        print("Function Ended")

    return wrapper

@decorator
def greet():
    print("Hello Sai")


greet()