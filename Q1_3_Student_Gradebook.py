# Name: Payal Kumari | Roll No: RU-26-02343 | Unit: 1 | Question: 1.3
students = []
n = int(input("Enter number of students: "))
subjects = ["Python", "Maths", "English", "Science"]

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"{subject} marks (0-100): ")) for subject in subjects)
    students.append((roll, name, marks))

print("\n--- STUDENT REPORT ---")
results = []
subject_totals = [0.0] * 4
passing_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    grade = "A" if percentage >= 80 else "B" if percentage >= 70 else "C" if percentage >= 60 else "D" if percentage >= 40 else "F"
    results.append((name, percentage, total, grade))
    subject_totals = [a + b for a, b in zip(subject_totals, marks)]
    if all(mark >= 40 for mark in marks):
        passing_all += 1
    print(f"{roll} | {name} | Total={total:.1f} | Percentage={percentage:.2f}% | Grade={grade}")

if results:
    topper = max(results, key=lambda item: item[1])
    lowest = min(results, key=lambda item: item[1])
    print("\nTopper:", topper[0], f"({topper[1]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[1]:.2f}%)")
    print("Subject averages:", {s: round(t / n, 2) for s, t in zip(subjects, subject_totals)})
    print("Students passing all subjects:", passing_all)
    ranked_names = tuple(item[0] for item in sorted(results, key=lambda item: item[1], reverse=True))
    print("Ranked student names:", ranked_names)
else:
    print("No student records entered.")
