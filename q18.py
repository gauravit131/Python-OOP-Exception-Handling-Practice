age = int(input("Enter age: "))

try:
    if age < 18:
        raise Exception("Not eligible to vote")
    print("Eligible")
except Exception as e:
    print(e)