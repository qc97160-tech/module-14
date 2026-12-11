class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def display(self):
        print(f"Employee: {self.first_name} {self.last_name}")
        print(f"Salary: ${self.salary:,.2f}")

    def calc_bonus(self, rate):
        return self.salary * rate

employee = Employee("Jane", "Smith", 60000)

employee.display()

rate = float(input("Enter the bonus rate (example 0.05): "))
bonus = employee.calc_bonus(rate)

print(f"Bonus: ${bonus:,.2f}")
