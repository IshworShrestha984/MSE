
# Grade Classifier

# Get the number of students and subjects
students = int(input("Enter the total number of students: "))
subjects = int(input("Enter the total number of subjects: "))

all_scores = []

# Enter scores for each student
for i in range(students):
    student_scores = []

    print(f"\nEnter scores for Student {i + 1}")

    for j in range(subjects):
        score = float(input(f"Enter score for Subject {j + 1}: "))
        student_scores.append(score)

    all_scores.append(student_scores)

# Calculate total, average, and grade
for i in range(students):

    total = sum(all_scores[i])
    average = total / subjects

    # Classify the grade
    if average >= 90:
        grade = "A"

    elif average >= 80:
        grade = "B"

    elif average >= 70:
        grade = "C"

    elif average >= 60:
        grade = "D"

    else:
        grade = "F"

    # Display the result
    print(f"\nStudent {i + 1}")
    print(f"Total Score: {total}")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")
