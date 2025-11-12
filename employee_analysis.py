import numpy as np
import pandas as pd

np.random.seed(42)

num_employees = 100

employee_ids = np.arange(1, num_employees + 1)
names = [f"Employee_{i}" for i in employee_ids]
departments = np.random.choice(['HR', 'IT', 'Finance', 'Sales', 'Marketing'], size=num_employees)
ages = np.random.randint(22, 55, size=num_employees)
experience = np.random.randint(1, 15, size=num_employees)
attendance_rate = np.random.uniform(70, 100, size=num_employees).round(2)
performance_score = np.random.uniform(60, 100, size=num_employees).round(2)
salary = (performance_score * 1500 + experience * 500 + np.random.randint(10000, 30000, size=num_employees)).astype(int)

df = pd.DataFrame({
    'Employee_ID': employee_ids,
    'Name': names,
    'Department': departments,
    'Age': ages,
    'Experience_Years': experience,
    'Attendance_%': attendance_rate,
    'Performance_Score': performance_score,
    'Salary': salary
})


df.to_csv("data/raw_data.csv", index=False)

print("✅ Step 1: Raw employee data generated and saved to 'data/raw_data.csv'")

df['Performance_Level'] = pd.cut(
    df['Performance_Score'],
    bins=[0, 70, 85, 100],
    labels=['Low', 'Average', 'High']
)

df['Salary_Band'] = pd.cut(
    df['Salary'],
    bins=[0, 40000, 70000, 100000, np.inf],
    labels=['Low', 'Medium', 'High', 'Top']
)

df.to_csv("data/employees.csv", index=False)
print("✅ Step 2: Transformed data saved to 'data/employees.csv'")

dept_summary = df.groupby('Department').agg({
    'Employee_ID': 'count',
    'Experience_Years': 'mean',
    'Attendance_%': 'mean',
    'Performance_Score': 'mean',
    'Salary': 'mean'
}).reset_index()

dept_summary.rename(columns={
    'Employee_ID': 'Total_Employees',
    'Experience_Years': 'Avg_Experience',
    'Attendance_%': 'Avg_Attendance',
    'Performance_Score': 'Avg_Performance',
    'Salary': 'Avg_Salary'
}, inplace=True)

dept_summary.to_csv("data/department_summary.csv", index=False)

print("✅ Step 3: Department summary saved to 'data/department_summary.csv'")
print("🎯 Data processing complete! You can now load CSVs into Power BI.")
