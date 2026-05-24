import pandas as pd

df = pd.read_csv("dataset/DataAnalyst.csv")

print(df.head())

print(df.isnull().sum())

df = df.drop_duplicates()

if "Salary Estimate" in df.columns:
    df["Salary Estimate"] = df["Salary Estimate"].fillna("Not Mentioned")

if "Company Name" in df.columns:
    df = df.dropna(subset=["Company Name"])

if "Location" in df.columns:
    df["Location"] = df["Location"].str.title()

df.to_csv("dataset/cleaned_jobs.csv", index=False)

print("Data Cleaning Completed Successfully")