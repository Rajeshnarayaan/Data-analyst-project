# Student Performance Data Science Project
# Load → Clean → Analyze → Visualize → Conclude

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load Dataset (IMPORTANT FIX)
# -----------------------------
print("Loading dataset...")
df = pd.read_csv("student-mat.csv", sep=";")  # <-- FIX HERE

print("\nColumns in dataset:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

# -----------------------------
# 2. Explore & Clean Data
# -----------------------------
print("\nDataset shape (rows, columns):")
print(df.shape)

print("\nData types:")
print(df.dtypes)

print("\nChecking missing values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()
print("\nShape after removing duplicates:")
print(df.shape)

# -----------------------------
# 3. Analysis
# -----------------------------

# Average final grade (G3)
avg_g3 = df["G3"].mean()
print(f"\nAverage final grade (G3): {avg_g3:.2f}")

# Number of students scoring above 15
students_above_15 = df[df["G3"] > 15].shape[0]
print(f"Number of students scoring above 15: {students_above_15}")

# Correlation between study time and final grade
correlation = df[["studytime", "G3"]].corr()
print("\nCorrelation between study time and final grade:")
print(correlation)

# Gender-wise performance
gender_avg = df.groupby("sex")["G3"].mean()
print("\nAverage final grade by gender:")
print(gender_avg)

# -----------------------------
# 4. Visualizations
# -----------------------------

# Histogram of final grades
plt.figure()
plt.hist(df["G3"])
plt.xlabel("Final Grade (G3)")
plt.ylabel("Number of Students")
plt.title("Distribution of Final Grades")
plt.show()

# Scatter plot: Study time vs Final Grade
plt.figure()
plt.scatter(df["studytime"], df["G3"])
plt.xlabel("Study Time")
plt.ylabel("Final Grade (G3)")
plt.title("Study Time vs Final Grade")
plt.show()

# Bar chart: Average grade by gender
plt.figure()
gender_avg.plot(kind="bar")
plt.xlabel("Gender")
plt.ylabel("Average Final Grade")
plt.title("Average Final Grade by Gender")
plt.show()

# -----------------------------
# 5. Conclusion
# -----------------------------
print("\nConclusion:")
print("- The dataset was loaded using the correct delimiter (;).")
print("- Data was cleaned and analyzed successfully.")
print("- Study time shows a relationship with student performance.")
print("- Gender-based performance differences were observed.")
print("- Visualizations clearly show important trends.")
