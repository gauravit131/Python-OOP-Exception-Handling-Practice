class Father:
    def showFather(self):
        print("Father method")

class Mother:
    def showMother(self):
        print("Mother method")

class Child(Father, Mother):
    pass

c = Child()
c.showFather()
c.showMother()