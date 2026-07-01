# IBM HR Employee Attrition Analysis

A data analytics project analyzing employee attrition patterns using the IBM HR Analytics dataset, combining Python-based EDA, Machine Learning prediction, and an interactive Power BI dashboard.

---

## 📌 Project Overview

This project analyzes **1,470 employee records** from the IBM HR Analytics dataset to uncover key drivers of employee attrition. The analysis spans data cleaning, exploratory data analysis, machine learning prediction, and an interactive single-page Power BI dashboard styled for executive-level reporting.

## 🛠️ Tools Used

- **Python (Pandas, Scikit-learn, Matplotlib, Seaborn)** — data cleaning, EDA, and ML model
- **Power BI** — interactive single-page dark-theme dashboard with DAX measures
- **Dataset:** IBM HR Analytics Attrition Dataset (Kaggle)

---

## 📊 Dashboard Preview

![Dashboard Preview](dashboard/screenshots/Dashboard_Preview.png)

---

## 🔑 Key Insights

- **Attrition Rate: 16.12%** — 237 out of 1,470 employees left
- **Young employees (18–25)** leave at the highest rate of 34% — highest attrition group
- **Sales Representatives** have a critical 40% attrition rate — highest among all job roles
- **Overtime employees** are 3x more likely to leave compared to those without overtime
- **Single employees** show significantly higher attrition (26%) vs married employees (13%)
- **Lower income** strongly predicts attrition — departing employees earned significantly less
- **ML Model** predicts employee attrition with **89% accuracy**

---

## 🤖 Machine Learning Model

- **Algorithm:** Logistic Regression
- **Accuracy:** 89%
- **Features used:** 33 employee attributes
- **Target:** Attrition (Yes/No)
- **Tools:** Scikit-learn, Pandas, StandardScaler

---

## 📊 Dashboard Features

- Dark navy theme with color-coded KPI cards
- Department filter buttons (Human Resources | R&D | Sales)
- 6 KPI Cards: Total Employees, Attrition Count, Attrition Rate, Avg Job Satisfaction, Avg Monthly Income, ML Model Accuracy
- 6 Charts: Age Group, Job Role, Marital Status, Educational Field, Overtime, Gender
- Key Insights panel with ML accuracy badge

---

## 📁 Repository Structure

```
IBM_HR_Attrition_Analysis/
├── data/
│   ├── HR_Attrition.csv
│   └── HR_Attrition_Cleaned.csv
├── dashboard/
│   ├── IBM_HR_Attrition_Dashboard.pbix
│   └── screenshots/
│       └── Dashboard_Preview.png
├── data_cleaning.py
├── eda.py
├── ml_model.py
└── README.md
```

---

## 🚀 How to Use

1. Run `data_cleaning.py` to clean the raw dataset
2. Run `eda.py` to generate exploratory analysis charts
3. Run `ml_model.py` to train and evaluate the ML model
4. Open `dashboard/IBM_HR_Attrition_Dashboard.pbix` in Power BI Desktop to explore the interactive dashboard
