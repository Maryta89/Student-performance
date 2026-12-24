# Student performance analysis

Which factors are related to the exam score of students? An exploratory analysis of 6,607 students with Python.

## Main results

- Attendance (r = 0.58) and hours studied (r = 0.45) have the strongest relationship with the exam score. Without the 43 scores above 80 the correlations are higher (0.67 and 0.52).
- In the combined model, one more percentage point of attendance goes with about 0.20 points, one more hour studied with about 0.30 points and one more tutoring session with about 0.50 points.
- Physical activity has a small effect (0.19 points per unit). Sleep hours have no effect.
- Each categorical factor explains at most 3 % of the variation. Gender and school type show no difference (p = 0.87 and 0.47).
- All factors together explain 73 % of the variation in scores (R² = 0.727). The numeric factors alone explain 60 % (R² = 0.598).

These are associations in observational data. They do not show that one factor causes another.

![Correlation of each numeric factor with exam score](student_correlations.png)
![Hours studied and attendance against exam score](student_hours_attendance.png)
![Score distribution and group means](student_groups.png)

## Questions

1. Which numeric factors are most strongly related to the exam score?
2. How much does the score change with attendance and with hours studied?
3. Do categorical factors, including gender and school type, show a difference?
4. How much of the variation in scores do all factors explain together?

## Repository structure

```
student_performance_analysis.ipynb   the full analysis
StudentPerformanceFactors.csv        the data
figures/                             charts (png for static images, html for interactive Plotly charts)
results/                             result tables as csv
requirements.txt
README.md
```

The interactive charts in `figures/*.html` are not displayed on GitHub. Download a file and open it in a browser.

## How to run

1. Clone the repository or download it as a zip file.
2. Install the requirements:

```
pip install -r requirements.txt
```

3. Open `student_performance_analysis.ipynb` in JupyterLab. Keep it in the same folder as the csv file.
4. Run `Kernel > Restart Kernel and Run All Cells`.

Tested with Python 3.12, pandas 2.3, NumPy 2.3, SciPy 1.16, statsmodels 0.15, Plotly 7.1 and matplotlib 3.10.

## Data

- File: `StudentPerformanceFactors.csv`, 6,607 rows and 20 columns.
- Numeric columns: hours studied, attendance, sleep hours, previous scores, tutoring sessions, physical activity, exam score.
- Categorical columns: parental involvement, access to resources, motivation level, family income, teacher quality, school type, gender and others.
- Missing values: 229 rows have a missing value in teacher quality, parental education level or distance from home. All rows are used. In the combined model, missing values form their own category.
- Source: [Student Performance Factors](https://www.kaggle.com/datasets/lainguyn123/student-performance-factors) by Lai Nguyen, Kaggle. License: CC0 (Public Domain).
- The data is synthetic. The results describe this dataset and not real students.

## Limitations

- The data is observational, so no causal conclusions.
- The source and the way the dataset was created are not verified. The numeric factors are almost uncorrelated with each other (largest 0.025), which is unusual in real school data.
- One exam score is 101, above the usual maximum of 100. It was kept. 43 scores above 80 lie far from the rest.
- Only linear relationships were tested, without interaction terms.
- The unit of "hours studied" is not documented in the data.

## Author

Maryam Talebzadeh. Data analytics portfolio: https://github.com/Maryta89
