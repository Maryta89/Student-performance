import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff

# خواندن فایل داده‌ها
df = pd.read_csv("StudentPerformanceFactors.csv")

# حذف ستون اضافی در صورت وجود
if df.columns[0] == "":
    df = df.drop(columns=df.columns[0])

# پاکسازی داده‌ها
df = df.dropna()

# تبدیل ستون‌های متنی به نوع category
categorical_cols = df.select_dtypes(include='object').columns
df[categorical_cols] = df[categorical_cols].astype('category')

# -----------------------------
# 1️⃣ Correlation Heatmap
correlation_matrix = df.select_dtypes(include='number').corr()
heatmap = ff.create_annotated_heatmap(
    z=correlation_matrix.values,
    x=list(correlation_matrix.columns),
    y=list(correlation_matrix.index),
    colorscale='Viridis'
)
heatmap.write_image("Correlation_Heatmap.png")  # 👈 ذخیره به صورت PNG

# -----------------------------
# 2️⃣ Distribution of Exam Scores
fig1 = px.histogram(df, x="Exam_Score", nbins=30, title="Distribution of Exam Scores")
fig1.write_image("Exam_Score_Distribution.png")

# -----------------------------
# 3️⃣ Impact of Hours Studied on Exam Score
fig2 = px.scatter(df, x="Hours_Studied", y="Exam_Score", trendline="ols",
                  title="Impact of Hours Studied on Exam Score")
fig2.write_image("Hours_Studied_vs_Exam_Score.png")

# -----------------------------
# 4️⃣ Boxplot of Exam Scores by Gender
fig3 = px.box(df, x="Gender", y="Exam_Score", title="Exam Scores by Gender")
fig3.write_image("Exam_Score_by_Gender.png")

# -----------------------------
# 5️⃣ Attendance vs Exam Score
fig4 = px.scatter(df, x="Attendance", y="Exam_Score", trendline="ols",
                  title="Attendance vs Exam Score")
fig4.write_image("Attendance_vs_Exam_Score.png")

# -----------------------------
# 6️⃣ Average Exam Score by School Type
avg_scores_by_school = df.groupby("School_Type")["Exam_Score"].mean().reset_index()
fig5 = px.bar(avg_scores_by_school, x="School_Type", y="Exam_Score",
              title="Average Exam Score by School Type")
fig5.write_image("Avg_Exam_Score_by_School_Type.png")


