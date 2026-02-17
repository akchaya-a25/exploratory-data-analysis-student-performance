
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

file_path = r"D:\Student_data\student_data.csv"   # Change if needed

if not os.path.exists(file_path):
    print(" File not found! Check the file path.")
    exit()

data = pd.read_csv(file_path)

print(" Dataset Loaded Successfully!\n")
print(data.head())

columns = ["freetime", "goout", "health", "absences", "Dalc", "Walc", "G3"]
df = data[columns]

print("\n Selected Columns:")
print(df.head())

print("\n Statistical Summary:")
print(df.describe())

print("\n Correlation with Final Marks (G3):")
print(df.corr(numeric_only=True)["G3"].sort_values(ascending=False))

def scatter_plot(x, y, xlabel, ylabel, title):
    plt.figure()
    plt.scatter(x, y)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.show()

scatter_plot(df["goout"], df["G3"], "Go Out", "Final Marks (G3)", "Go Out vs Marks")
scatter_plot(df["freetime"], df["G3"], "Free Time", "Final Marks (G3)", "Free Time vs Marks")
scatter_plot(df["health"], df["G3"], "Health", "Final Marks (G3)", "Health vs Marks")
scatter_plot(df["absences"], df["G3"], "Absences", "Final Marks (G3)", "Absences vs Marks")
scatter_plot(df["Dalc"], df["G3"], "Daily Alcohol", "Final Marks (G3)", "Daily Alcohol vs Marks")
scatter_plot(df["Walc"], df["G3"], "Weekend Alcohol", "Final Marks (G3)", "Weekend Alcohol vs Marks")

plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap of Student Performance Factors")
plt.show()

print("\n FINAL INSIGHTS:")
print("1. Absences generally reduce final marks.")
print("2. Higher alcohol consumption may negatively impact marks.")
print("3. Social life slightly affects performance.")
print("4. Health and free time show moderate influence.")

print("\n Project Completed Successfully!")
