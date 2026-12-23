import random
names = ["Alex", "Jordan", "Taylor", "Morgan", "Sam"]
scores = {student:random.randint(1,100) for student in names}
passed_students = {student:scores[student] for student in scores if scores[student] >= 60}
print(passed_students)