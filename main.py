from math import ceil

print("Введите оценки через пробел")
current_grades = list(map(int, input().split()))
current_arithmetic_mean = sum(current_grades) / len(current_grades)
print(f"Текущий средний балл: {current_arithmetic_mean}")
wanted_grade = int(input("Какую оценку вы хотите получить? "))

min_wanted_grade = wanted_grade - 0.5

for grade in range(wanted_grade, 11):
    print(
        f"Чтобы получить итоговую оценку {wanted_grade} вам нужно {ceil((len(current_grades) * (min_wanted_grade - current_arithmetic_mean)) / (grade - min_wanted_grade))} оценок {grade}"
    )
