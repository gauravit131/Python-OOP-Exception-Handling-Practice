try:
    a = int(input("Enter first: "))
    b = int(input("Enter second: "))
    print(a / b)

except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Division by zero not allowed")