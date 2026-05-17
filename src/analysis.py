# ============================================
# CODEALPHA - EXPLORATORY DATA ANALYSIS (EDA)
# ============================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------
# LOAD DATASET
# --------------------------------------------

df = pd.read_csv('data/StudentsPerformance.csv', sep='\t')

# --------------------------------------------
# DISPLAY FIRST 5 ROWS
# --------------------------------------------

print("FIRST 5 ROWS")
print(df.head())

# --------------------------------------------
# DATASET SHAPE
# --------------------------------------------

print("\nDATASET SHAPE")
print(df.shape)

# --------------------------------------------
# DATASET INFORMATION
# --------------------------------------------

print("\nDATASET INFO")
print(df.info())

# --------------------------------------------
# CHECK MISSING VALUES
# --------------------------------------------

print("\nMISSING VALUES")
print(df.isnull().sum())

# --------------------------------------------
# STATISTICAL SUMMARY
# --------------------------------------------

print("\nSTATISTICAL SUMMARY")
print(df.describe())

# --------------------------------------------
# AVERAGE SCORES BY GENDER
# --------------------------------------------

print("\nAVERAGE SCORES BY GENDER")

print(
    df.groupby('gender')[
        ['math score',
         'reading score',
         'writing score']
    ].mean()
)

# ============================================
# VISUALIZATIONS
# ============================================

# --------------------------------------------
# HISTOGRAM
# --------------------------------------------

plt.figure(figsize=(8,5))

plt.hist(
    df['math score'],
    bins=10
)

plt.title('Distribution of Math Scores')
plt.xlabel('Math Score')
plt.ylabel('Frequency')

plt.savefig('images/histogram.png')

plt.show()

# --------------------------------------------
# BOXPLOT
# --------------------------------------------

plt.figure(figsize=(8,5))

sns.boxplot(
    x='gender',
    y='math score',
    data=df
)

plt.title('Math Scores by Gender')

plt.savefig('images/boxplot.png')

plt.show()

# --------------------------------------------
# HEATMAP
# --------------------------------------------

plt.figure(figsize=(8,5))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True
)

plt.title('Correlation Heatmap')

plt.savefig('images/heatmap.png')

plt.show()

# --------------------------------------------
# PAIRPLOT
# --------------------------------------------

pairplot = sns.pairplot(
    df[
        ['math score',
         'reading score',
         'writing score']
    ]
)

pairplot.savefig('images/pairplot.png')

plt.show()

# --------------------------------------------
# SCATTERPLOT
# --------------------------------------------

plt.figure(figsize=(8,5))

sns.scatterplot(
    x='reading score',
    y='writing score',
    data=df
)

plt.title('Reading vs Writing Scores')

plt.savefig('images/scatterplot.png')

plt.show()

# --------------------------------------------
# COUNTPLOT
# --------------------------------------------

plt.figure(figsize=(8,5))

sns.countplot(
    x='gender',
    data=df
)

plt.title('Count of Students by Gender')

plt.savefig('images/countplot.png')

plt.show()

# ============================================
# FINAL MESSAGE
# ============================================

print("\nEDA COMPLETED SUCCESSFULLY")