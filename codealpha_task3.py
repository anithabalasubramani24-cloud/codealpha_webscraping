Python

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Titanic Dataset
df = sns.load_dataset('titanic')

# Fill Missing Age Values
df['age'] = df['age'].fillna(df['age'].median())

# Set Style
sns.set_theme(style="whitegrid")

# Create Dashboard
fig, axes = plt.subplots(2, 2, figsize=(12, 9))

fig.suptitle("TITANIC DATA VISUALIZATION DASHBOARD",
             fontsize=16)

# 1. Survival Count by Gender
sns.countplot(data=df, x='sex', hue='survived',
              ax=axes[0, 0])

axes[0, 0].set_title("Survival Count by Gender")
axes[0, 0].set_xlabel("Gender")
axes[0, 0].set_ylabel("Passenger Count")

# 2. Survival Rate by Class
sns.barplot(data=df, x='class', y='survived',
            hue='class', legend=False,
            ax=axes[0, 1])

axes[0, 1].set_title("Survival Rate by Class")
axes[0, 1].set_xlabel("Passenger Class")
axes[0, 1].set_ylabel("Survival Rate")

# 3. Age Distribution
sns.histplot(data=df, x='age', bins=20,
             kde=True, ax=axes[1, 0])

axes[1, 0].set_title("Age Distribution")
axes[1, 0].set_xlabel("Age")
axes[1, 0].set_ylabel("Frequency")

# 4. Correlation Heatmap
numeric_df = df[
    ['survived', 'pclass', 'age',
     'sibsp', 'parch', 'fare']
]

sns.heatmap(numeric_df.corr(),
            annot=True,
            cmap='coolwarm',
            fmt=".2f",
            ax=axes[1, 1])

axes[1, 1].set_title("Correlation Heatmap")

# Adjust Layout
plt.tight_layout()

# Save Dashboard
plt.savefig("titanic_visualization_dashboard.png",
            dpi=300)

print("Data Visualization Completed Successfully!")
print("Dashboard saved successfully!")

# Display Dashboard
plt.show()
