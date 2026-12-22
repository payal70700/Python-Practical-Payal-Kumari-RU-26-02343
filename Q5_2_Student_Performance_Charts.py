# Name: Payal Kumari | Roll No: RU-26-02343 | Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": [f"Student {i}" for i in range(1, 21)],
    "Python": [78, 85, 67, 90, 56, 72, 88, 64, 91, 75, 69, 82, 58, 95, 73, 80, 62, 87, 77, 84],
    "Maths": [70, 82, 65, 88, 60, 74, 91, 68, 86, 79, 72, 80, 55, 93, 76, 83, 64, 89, 71, 85],
    "English": [80, 76, 72, 85, 62, 78, 89, 70, 92, 74, 68, 84, 59, 90, 77, 81, 66, 88, 73, 86],
    "Science": [75, 88, 63, 91, 58, 70, 85, 66, 94, 78, 71, 83, 60, 96, 74, 82, 65, 90, 76, 87],
    "Computer": [88, 90, 70, 95, 65, 80, 92, 72, 96, 83, 75, 89, 62, 98, 81, 86, 69, 93, 79, 91]
}
df = pd.DataFrame(data)
subjects = ["Python", "Maths", "English", "Science", "Computer"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = df["Percentage"].apply(
    lambda p: "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 40 else "F"
)

print("--- STUDENT PERFORMANCE ---")
print(df.to_string(index=False))
print("\nSubject averages:\n", df[subjects].mean())
print("\nGrade counts:\n", df["Grade"].value_counts())

# 1. Bar chart: subject averages
averages = df[subjects].mean()
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# 2. Pie chart: grade distribution
grade_counts = df["Grade"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(7, 6))
explode = [0.08 if grade == grade_counts.idxmax() else 0 for grade in grade_counts.index]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(title="Grades")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# 3. Histogram: overall percentages
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved three PNG charts and student_performance.csv")
