try:
    number = int(input("Enter a Number: "))
    print(1/number)
except ZeroDivisionError:
    print("You cant divide my 0 idiot")
except ValueError:
    print("Enter only numbers in integer format")
except Exception:
    print("Something is wrong")
finally:
    print("Do some clean up here ")
