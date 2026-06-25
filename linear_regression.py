import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm
import statsmodels.formula.api as smf

# Load the dataset
df = pd.read_csv('marketing_and_sales_data_evaluate_lr.csv')

# Look at the first few rows
print("--- First 5 Rows ---")
print(df.head())

# Check for missing values and column types
print("\n--- Data Summary ---")
df.info()

# Check how many missing values are in each column
print("Missing values per column:")
print(df.isnull().sum())

# Drop rows with missing values to clean the data
df_clean = df.dropna().copy()

# Confirm they are gone
print("\nMissing values after cleaning:")
print(df_clean.isnull().sum())