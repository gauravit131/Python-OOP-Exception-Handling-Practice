class Employee:
    company_name = "ABC Pvt Ltd"

    def __init__(self, employee_name):
        self.employee_name = employee_name

e1 = Employee("Gaurav")
print(Employee.company_name)
print(e1.employee_name)