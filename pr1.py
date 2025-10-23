def get_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'Fail'

marks = int(input("Enter student's marks: "))
grade = get_grade(marks)
print(f"Grade: {grade}")

marks = []
for i in range(5):
    mark = int(input(f"Enter marks for subject {i+1}: "))
    marks.append(mark)

average = sum(marks) / len(marks)
grade = get_grade(average)

print(f"Average Marks: {average}")
print(f"Grade: {grade}")
