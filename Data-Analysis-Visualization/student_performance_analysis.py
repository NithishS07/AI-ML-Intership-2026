from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Project folders
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "student_marks.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

SUBJECTS = ["Maths", "Science", "English", "Computer"]


def main():
    # 1. Load the dataset
    df = pd.read_csv(DATA_FILE)

    print("\n--- Original Dataset ---")
    print(df.to_string(index=False))

    # 2. Explore the dataset
    print("\n--- Dataset Information ---")
    print("Shape (rows, columns):", df.shape)
    print("\nColumn data types:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isnull().sum())

    # 3. Clean the dataset
    df = df.drop_duplicates().copy()

    # Convert mark columns to numeric values and fill missing marks
    for subject in SUBJECTS:
        df[subject] = pd.to_numeric(df[subject], errors="coerce")
        df[subject] = df[subject].fillna(df[subject].median())

    # NumPy is used to calculate each student's average
    df["Average"] = np.round(df[SUBJECTS].mean(axis=1), 2)

    # A student fails if any subject mark is below 35
    df["Result"] = np.where((df[SUBJECTS] < 35).any(axis=1), "Fail", "Pass")

    print("\n--- Cleaned and Analyzed Dataset ---")
    print(df.to_string(index=False))

    # 4. Simple analysis
    subject_averages = df[SUBJECTS].mean().round(2)
    top_student = df.loc[df["Average"].idxmax()]

    print("\n--- Analysis Summary ---")
    print("Number of students:", len(df))
    print("\nAverage mark by subject:")
    print(subject_averages)
    print("\nTop student:", top_student["Student"])
    print("Top student's average:", top_student["Average"])
    print("\nPass/fail counts:")
    print(df["Result"].value_counts())

    # Save cleaned dataset
    cleaned_file = OUTPUT_DIR / "cleaned_student_results.csv"
    df.to_csv(cleaned_file, index=False)

    # 5. Bar chart: average marks of each student
    plt.figure(figsize=(10, 5))
    plt.bar(df["Student"], df["Average"])
    plt.title("Average Marks by Student")
    plt.xlabel("Student")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "bar_chart_student_averages.png")
    plt.close()

    # 6. Line chart: average marks by subject
    plt.figure(figsize=(8, 5))
    plt.plot(subject_averages.index, subject_averages.values, marker="o")
    plt.title("Average Performance by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "line_chart_subject_averages.png")
    plt.close()

    # 7. Pie chart: pass/fail distribution
    result_counts = df["Result"].value_counts().reindex(
        ["Pass", "Fail"], fill_value=0
    )
    plt.figure(figsize=(6, 6))
    plt.pie(
        result_counts.values,
        labels=result_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Student Pass/Fail Distribution")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "pie_chart_pass_fail.png")
    plt.close()

    print("\nProject completed successfully!")
    print("Cleaned data and charts are saved in the 'outputs' folder.")


if __name__ == "__main__":
    main()
