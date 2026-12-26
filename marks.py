def average(marks):
    return sum(marks) / len(marks)

def result(marks):
    if min(marks) >= 35:
        return "Pass"
    else:
        return "Fail"

students = {
    "Student A": [78, 65, 82],
    "Student B": [45, 30, 55],
    "Student C": [90, 88, 95],
}

for name, marks in students.items():
    print(name, round(average(marks), 2), result(marks))