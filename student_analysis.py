
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load Dataset
df = pd.read_csv("student_performance.csv")

print("\n===== STUDENT360 ANALYTICS =====")
print("Total Students:", len(df))

# 2. Check Missing Values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# 3. Handle Missing Values
score_cols = ["CIA1", "CIA2", "Lab"]

for col in score_cols:
    df[col] = df.groupby("Department")[col].transform(
        lambda x: x.fillna(x.median())
    )

# 4. Calculate Performance
df["Average"] = np.round(
    df[score_cols].mean(axis=1) * 2, 2
)

df["CIA_Progress"] = df["CIA2"] - df["CIA1"]

# 5. Assign Grades
def get_grade(avg):
    if avg >= 90:
        return "O"
    elif avg >= 80:
        return "A+"
    elif avg >= 70:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    return "F"

df["Grade"] = df["Average"].apply(get_grade)

# 6. Student Risk Classification
def risk_status(row):
    if row["Attendance"] < 75 or row["Average"] < 50:
        return "High Risk"
    elif row["CIA_Progress"] < 0:
        return "Needs Attention"
    return "On Track"

df["Status"] = df.apply(risk_status, axis=1)

# 7. Display Insights
print("\n===== TOP PERFORMER =====")
top = df.loc[df["Average"].idxmax()]
print(top["Student_Name"], "-", top["Average"])

print("\n===== DEPARTMENT PERFORMANCE =====")
print(df.groupby("Department")["Average"].mean().round(2))

print("\n===== STUDENT STATUS =====")
print(df["Status"].value_counts())

# 8. Save Analyzed Dataset
df.to_csv("student360_report.csv", index=False)

# 9. Create Charts
fig, axes = plt.subplots(2, 2, figsize=(14, 9))

# Chart 1: Department Performance
df.groupby("Department")["Average"].mean().plot(
    kind="bar", ax=axes[0, 0], title="Department Performance"
)
axes[0, 0].set_ylabel("Average Score (%)")

# Chart 2: Grade Distribution
df["Grade"].value_counts().plot(
    kind="bar", ax=axes[0, 1], title="Grade Distribution"
)

# Chart 3: Attendance vs Performance
axes[1, 0].scatter(df["Attendance"], df["Average"])
axes[1, 0].set_title("Attendance vs Academic Performance")
axes[1, 0].set_xlabel("Attendance (%)")
axes[1, 0].set_ylabel("Average (%)")

# Chart 4: Student Risk Analysis
df["Status"].value_counts().plot(
    kind="bar", ax=axes[1, 1], title="Student Risk Analysis"
)

plt.tight_layout()
plt.savefig("student360_dashboard.png", dpi=200)

print("\nReport saved: student360_report.csv")
print("Dashboard saved: student360_dashboard.png")

plt.show()
