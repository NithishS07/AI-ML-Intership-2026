# Student Performance Data Analysis

An intermediate Python data analysis mini project using Pandas, NumPy, and Matplotlib.

## Project objectives
- Load and explore a student marks dataset (CSV).
- Identify and handle missing values.
- Remove duplicate records.
- Calculate student averages and pass/fail results.
- Visualize results using bar, line, and pie charts.

## Tools and libraries
- Python 3
- Pandas
- NumPy
- Matplotlib

## Project structure
```text
Student-Performance-Data-Analysis/
├── data/
│   └── student_marks.csv
├── outputs/
├── student_performance_analysis.py
├── requirements.txt
└── README.md
```

## Setup
Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## Run
From this project folder, run:

```bash
python student_performance_analysis.py
```

On Windows, you can also use:

```bash
py student_performance_analysis.py
```

The program prints the dataset exploration and analysis summary. It saves a cleaned CSV and three charts in the `outputs` folder.

## Data cleaning
- Removes duplicate student records.
- Converts subject marks to numeric values.
- Fills missing marks with the median for that subject.

## Analysis and visualizations
- Student average marks and top-performing student.
- Subject-wise average marks.
- Pass/fail distribution. A student fails if any subject mark is below 35.

## Author
Your Name
