import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Read CSV file
data = pd.read_csv("student_marks.csv")

# Subject columns
subjects = ["Maths", "Science", "English", "Computer"]

# Calculate total and average
data["Total"] = data[subjects].sum(axis=1)
data["Average"] = data[subjects].mean(axis=1)

# Display complete student data
print("\n===== STUDENT PERFORMANCE ANALYSIS =====")
print(data.to_string(index=False))

# Find highest and lowest performers
highest = data.loc[data["Average"].idxmax()]
lowest = data.loc[data["Average"].idxmin()]

print("\n===== STUDENT RESULTS =====")
print("Highest Performer:", highest["Name"])
print("Highest Average:", highest["Average"])

print("Lowest Performer:", lowest["Name"])
print("Lowest Average:", lowest["Average"])

print("\n===== SUBJECT AVERAGES =====")
print(data[subjects].mean())

# Save complete results
data.to_csv("output/student_results.csv", index=False)

# Bar chart
plt.figure(figsize=(8, 5))
plt.bar(data["Name"], data["Average"])
plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.savefig("output/student_bar_chart.png")
plt.show()

# Heatmap
plt.figure(figsize=(8, 5))
sns.heatmap(data[subjects], annot=True, cmap="coolwarm")
plt.title("Subject-wise Student Performance")
plt.savefig("output/student_heatmap.png")
plt.show()

print("\n===== PROJECT COMPLETED SUCCESSFULLY =====")
print("All results and charts saved in output folder!")
