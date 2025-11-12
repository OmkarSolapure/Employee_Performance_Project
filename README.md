# Employee Performance Analysis

This project analyzes employee performance data using **NumPy**, **Pandas**, and **Power BI**.  
It demonstrates data generation, transformation, and visualization to derive HR insights.

---

## 🔧 Technologies Used
- Python (NumPy, Pandas)
- Power BI (for dashboard visualization)
- CSV data storage

---

## 🧠 Project Workflow
1. **Data Generation**:  
   Synthetic employee dataset created using NumPy (age, experience, salary, performance, attendance).
2. **Data Cleaning & Transformation**:  
   Using Pandas to create performance and salary bands, and derive key metrics.
3. **Aggregation**:  
   Department-level summaries prepared for analysis.
4. **Visualization**:  
   Power BI used to explore patterns such as:
   - Top-performing departments  
   - Correlation between experience, performance, and salary  
   - Attendance vs Performance trends  

---

## 📊 Files
| File | Description |
|------|--------------|
| `data/raw_data.csv` | Raw generated employee data |
| `data/employees.csv` | Cleaned employee dataset |
| `data/department_summary.csv` | Department-level performance summary |
| `reports/Employee_Performance.pbix` | Power BI dashboard |

---

## 📈 Insights (Example)
- IT and Sales departments show the highest average performance.  
- Employees with 8–10 years of experience have better consistency.  
- Higher attendance rates often correlate with higher performance scores.

---

## 🚀 How to Run
```bash
pip install -r requirements.txt
python employee_analysis.py
