import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv('HR_Attrition.csv')

# Basic info
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing values:\n", df.isnull().sum())
print("\nData types:\n", df.dtypes)
print("\nAttrition value counts:\n", df['Attrition'].value_counts())

# Clean data
# Convert Attrition to binary (Yes=1, No=0)
df['Attrition_Binary'] = df['Attrition'].map({'Yes': 1, 'No': 0})

# Drop unnecessary columns
df = df.drop(['EmployeeCount', 'Over18', 'StandardHours'], axis=1)

# Save cleaned data
df.to_csv('HR_Attrition_Cleaned.csv', index=False)
print("\n✅ Cleaned data saved! Shape:", df.shape)
print("\nAttrition Rate: {:.2f}%".format(df['Attrition_Binary'].mean() * 100))