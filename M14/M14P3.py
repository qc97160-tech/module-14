rates = {
    "I": 250,
    "O": 500,
    "X": 800,
    "G": 250
}

class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def calc_tuition(self):
        if self.district_code in rates:
            return self.credits * rates[self.district_code]
        else:
            return self.credits * 500

students = [
    Student("Anna", "Lopez", "I", 12),
    Student("Ben", "Carter", "O", 9),
    Student("Chen", "Wei", "X", 10),
    Student("Dana", "Reed", "G", 6)
]

for student in students:
    print(f"{student.first_name} {student.last_name}")
    print(f"District code: {student.district_code}")
    print(f"Credits: {student.credits}")
    print(f"Tuition owed: ${student.calc_tuition():,.2f}")
    print()
