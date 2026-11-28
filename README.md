
# Student360 Analytics

## Student Performance Data Analysis

Student360 Analytics is a Python-based data analysis project that analyzes engineering students' academic performance, attendance, and study habits.

## Features

- Student performance analysis
- Missing value detection and handling
- Average score calculation
- Automatic grade assignment
- Student risk classification
- Department-wise performance analysis
- Data visualization dashboard
- Analyzed report generation

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- CSV Dataset

## Project Files

- `student_performance.csv` – Input student dataset
- `student_analysis.py` – Main Python program
- `student360_report.csv` – Analyzed student report
- `student360_dashboard.png` – Visualization dashboard

## Analysis Method

1. Load student data from a CSV file.
2. Identify missing values.
3. Handle missing marks using department-wise median values.
4. Calculate student average scores.
5. Assign grades based on performance.
6. Classify students based on attendance and academic performance.
7. Generate charts and an analyzed CSV report.

## Sample Results

- Total Students: 20
- Top Performer: Monisha
- Highest Average: 97.33%
- On Track: 14 students
- High Risk: 6 students

## How to Run

Install the required libraries:

```bash
python -m pip install pandas numpy matplotlib
```

Run the project:

```bash
python student_analysis.py
```

## Dataset Note

This project uses a sample synthetic dataset created for educational and demonstration purposes. It does not contain actual student records.

## Author

Kannika M
