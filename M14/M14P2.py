class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def calc_tuition(self):
        if self.district_code == "I":
            return self.credits * 250
        else:
            return self.credits * 500

student1 = Student("Anna", "Lopez", "I", 12)
student2 = Student("Ben", "Carter", "O", 9)

print(f"{student1.first_name} {student1.last_name}")
print(f"District code: {student1.district_code}")
print(f"Credits: {student1.credits}")
print(f"Tuition owed: ${student1.calc_tuition():,.2f}")

print()

print(f"{student2.first_name} {student2.last_name}")
print(f"District code: {student2.district_code}")
print(f"Credits: {student2.credits}")
print(f"Tuition owed: ${student2.calc_tuition():,.2f}")
