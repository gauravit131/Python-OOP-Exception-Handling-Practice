try:
    a = int(input("A: "))
    b = int(input("B: "))
    result = a / b
except Exception as e:
    print("Error:", e)
else:
    print("Result:", result)