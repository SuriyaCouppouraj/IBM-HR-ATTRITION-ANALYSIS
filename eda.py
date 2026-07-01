import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('HR_Attrition_Cleaned.csv')

sns.set_style("whitegrid")
fig, axes = plt.subplots(2, 3, figsize=(16, 10))

# 1. Attrition count
df['Attrition'].value_counts().plot(kind='bar', ax=axes[0,0], color=['#2ecc71','#e74c3c'])
axes[0,0].set_title('Attrition Count')
axes[0,0].tick_params(axis='x', rotation=0)

# 2. Attrition by Department
df.groupby('Department')['Attrition_Binary'].mean().mul(100).plot(kind='bar', ax=axes[0,1], color='#3498db')
axes[0,1].set_title('Attrition Rate by Department (%)')
axes[0,1].tick_params(axis='x', rotation=30)

# 3. Attrition by Age
df.groupby('Age')['Attrition_Binary'].mean().plot(ax=axes[0,2], color='#e74c3c')
axes[0,2].set_title('Attrition Rate by Age')

# 4. Attrition by Job Role
df.groupby('JobRole')['Attrition_Binary'].mean().mul(100).sort_values().plot(kind='barh', ax=axes[1,0], color='#9b59b6')
axes[1,0].set_title('Attrition Rate by Job Role (%)')

# 5. Monthly Income vs Attrition
df.boxplot(column='MonthlyIncome', by='Attrition', ax=axes[1,1])
axes[1,1].set_title('Monthly Income vs Attrition')

# 6. Job Satisfaction vs Attrition
df.groupby('JobSatisfaction')['Attrition_Binary'].mean().mul(100).plot(kind='bar', ax=axes[1,2], color='#f39c12')
axes[1,2].set_title('Attrition by Job Satisfaction')
axes[1,2].tick_params(axis='x', rotation=0)

plt.suptitle('IBM HR Attrition - EDA', fontsize=16)
plt.tight_layout()
plt.savefig('eda_charts.png', dpi=150)
plt.show()
print("✅ EDA complete!")