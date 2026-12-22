
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# ==================================
# PART 1: NUMPY
# ==================================

print("\n========== NUMPY ==========")

# Create marks array (4 students x 3 subjects)
marks = np.array([
    [78, 85, 90],
    [88, 76, 80],
    [92, 89, 95],
    [70, 75, 72]
])

print("Marks Array:")
print(marks)

# Shape
print("Shape:", marks.shape)

# Student averages (axis=1)
student_avg = np.mean(marks, axis=1)
print("Student averages:", np.round(student_avg, 2))

# Subject averages (axis=0)
subject_avg = np.mean(marks, axis=0)
print("Subject averages:", np.round(subject_avg, 2))

# Add 5 grace marks using broadcasting
grace_marks = marks + 5
print("Marks after grace marks:")
print(grace_marks)

# Weighted scores using np.dot
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)

print("Weighted scores:", np.round(weighted_scores, 2))


# ==================================
# PART 2: PANDAS
# ==================================

print("\n========== PANDAS ==========")

# Load employees CSV
df = pd.read_csv("employees.csv")

print("\nFirst 5 Employees:")
print(df.head())

# DataFrame information
print("\nDataFrame Information:")
df.info()

# Statistical description
print("\nStatistical Description:")
print(df.describe())

# Using loc
print("\nEmployees from Chennai:")
print(df.loc[df["city"] == "Chennai"])

# Using iloc
print("\nFirst 3 Rows:")
print(df.iloc[0:3, 0:5])

# Filtering
print("\nEmployees with salary above 50000:")
print(df[df["salary"] > 50000])


# ==================================
# PART 3: DATA CLEANING
# ==================================

print("\n========== DATA CLEANING ==========")

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Convert salary to numeric
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

# Fill missing salaries with median
median_salary = df["salary"].median()
df["salary"] = df["salary"].fillna(median_salary)

# Correct data types
df["employee_id"] = df["employee_id"].astype(int)
df["name"] = df["name"].astype(str)
df["department"] = df["department"].astype(str)
df["city"] = df["city"].astype(str)

print("\nMedian salary:", median_salary)

print("\nCleaned Employee Data:")
print(df)

print("\nData types after cleaning:")
print(df.dtypes)


# ==================================
# PART 4: GROUPBY AND AGGREGATION
# ==================================

print("\n========== GROUPBY ==========")

department_summary = df.groupby("department").agg(
    headcount=("employee_id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\nDepartment Summary:")
print(department_summary)

print("\nHeadcount:")
for department, count in department_summary["headcount"].items():
    print(department, count)


# ==================================
# PART 5: MERGE OPERATIONS
# ==================================

print("\n========== MERGE OPERATIONS ==========")
import os

print("Current folder:", os.getcwd())
print("Files available:", os.listdir())

# Load departments CSV
departments = pd.read_csv("departments.csv")

# INNER JOIN
inner_result = pd.merge(
    df, departments,
    on="department",
    how="inner"
)

print("\nINNER JOIN:")
print(inner_result)

# LEFT JOIN
left_result = pd.merge(
    departments, df,
    on="department",
    how="left",
    indicator=True
)

print("\nLEFT JOIN:")
print(left_result)

# Find departments with no employees
no_employees = left_result[
    left_result["_merge"] == "left_only"
]

print("\nDepartments with no employees:")
print(no_employees[["department", "head"]])

# OUTER JOIN
outer_result = pd.merge(
    df, departments,
    on="department",
    how="outer",
    indicator=True
)

print("\nOUTER JOIN:")
print(outer_result)

print("\nDepartments without employees in outer join:")
print(
    outer_result.loc[
        outer_result["_merge"] == "right_only",
        "department"
    ].unique()
)


# ==================================
# PART 6: MATPLOTLIB CHARTS
# ==================================

print("\n========== MATPLOTLIB ==========")

# Create charts folder
os.makedirs("charts", exist_ok=True)

# 1. BAR CHART
plt.figure(figsize=(8, 5))

plt.bar(
    department_summary.index,
    department_summary["average_salary"],
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/bar_chart.png")
plt.show()

print("Bar Chart Insight: IT has the highest average salary among the departments.")


# 2. HISTOGRAM
plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    label="Salary Distribution",
    edgecolor="black"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("charts/histogram.png")
plt.show()

print("Histogram Insight: Most employee salaries are concentrated around the middle salary range.")


# 3. SCATTER PLOT
plt.figure(figsize=(8, 5))

plt.scatter(
    df["employee_id"],
    df["salary"],
    label="Employee Salary",
    marker="o"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/scatter_plot.png")
plt.show()

print("Scatter Plot Insight: The chart shows how salary varies across different employee IDs.")


# 4. LINE CHART
plt.figure(figsize=(8, 5))

plt.plot(
    department_summary.index,
    department_summary["average_salary"],
    marker="o",
    label="Average Salary"
)

plt.title("Department-wise Average Salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/line_chart.png")
plt.show()

print("Line Chart Insight: The average salary varies across departments, with IT having the highest value.")


print("\n========== TASK 3 COMPLETED SUCCESSFULLY ==========")
print("All 4 charts saved inside the charts folder.")
