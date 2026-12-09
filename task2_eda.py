import pandas as pd
import seaborn as sns

# Load Dataset
df = sns.load_dataset('titanic')

# 1. Display First 5 Rows
print("FIRST 5 ROWS")
print(df.head())

# 2. Dataset Information
print("\nDATASET INFORMATION")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print(df.dtypes)

# 3. Check Missing Values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 4. Data Cleaning
df['age'] = df['age'].fillna(df['age'].median())
df['embarked'] = df['embarked'].fillna(df['embarked'].mode()[0])
df.drop(columns=['deck'], inplace=True)

# 5. Check Missing Values Again
print("\nAFTER DATA CLEANING")
print(df.isnull().sum())

# 6. Statistical Analysis
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 7. Survival Rate by Gender
print("\nSURVIVAL RATE BY GENDER")
print(df.groupby('sex')['survived'].mean() * 100)

# 8. Survival Rate by Class
print("\nSURVIVAL RATE BY CLASS")
print(df.groupby('class', observed=False)['survived'].mean() * 100)

# 9. Save Cleaned Dataset
df.to_csv("cleaned_titanic_data.csv", index=False)

print("\nEDA COMPLETED SUCCESSFULLY!")
