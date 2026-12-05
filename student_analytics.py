
import pandas as pd

# Read number of students
n = int(input())

# Create lists
names = []
mark1 = []
mark2 = []
mark3 = []
attendance = []

# Read student details
for i in range(n):
    data = input().split()

    names.append(data[0])
    mark1.append(float(data[1]))
    mark2.append(float(data[2]))
    mark3.append(float(data[3]))
    attendance.append(float(data[4]))

# Create DataFrame
df = pd.DataFrame({
    "Name": names,
    "Mark1": mark1,
    "Mark2": mark2,
    "Mark3": mark3,
    "Attendance": attendance
})

# Calculate each student's average
df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

# Check pass or fail
df["Result"] = df.apply(
    lambda row: "Pass" if
    row["Mark1"] >= 40 and
    row["Mark2"] >= 40 and
    row["Mark3"] >= 40 and
    row["Attendance"] >= 75
    else "Fail",
    axis=1
)

# Calculate class average
class_average = df["Average"].mean()

# Find student with highest average
top_index = df["Average"].idxmax()
topper_name = df.loc[top_index, "Name"]
topper_average = df.loc[top_index, "Average"]

# Count passed students
pass_count = (df["Result"] == "Pass").sum()

# Find failed students
failed_students = df.loc[df["Result"] == "Fail", "Name"].tolist()

if len(failed_students) == 0:
    failed_names = "None"
else:
    failed_names = ", ".join(failed_students)

# Save report as CSV
df.to_csv("student_report.csv", index=False)

# Display results
print(f"Class Average: {class_average:.2f}")
print(f"Highest Average: {topper_name} ({topper_average:.2f})")
print(f"Students Passed: {pass_count}")
print(f"Failed Students: {failed_names}")
print("Report saved as student_report.csv")
