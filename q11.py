class Circle:
    def area(self):
        print("Area of Circle")

class Square:
    def area(self):
        print("Area of Square")

shapes = [Circle(), Square()]

for s in shapes:
    s.area()