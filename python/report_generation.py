import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_jobs.csv")

# -----------------------------
# Top Companies Chart
# -----------------------------
top_companies = df["Company Name"].value_counts().head(10)

plt.figure(figsize=(10,5))
top_companies.plot(kind="bar")

plt.title("Top Hiring Companies")
plt.xlabel("Company")
plt.ylabel("Job Count")

plt.tight_layout()

plt.savefig("reports/top_companies.png")

plt.close()

# -----------------------------
# Job Locations Chart
# -----------------------------
top_locations = df["Location"].value_counts().head(10)

plt.figure(figsize=(10,5))
top_locations.plot(kind="bar")

plt.title("Top Job Locations")
plt.xlabel("Location")
plt.ylabel("Number of Jobs")

plt.tight_layout()

plt.savefig("reports/top_locations.png")

plt.close()

# -----------------------------
# Company Rating Chart
# -----------------------------
if "Rating" in df.columns:

    ratings = df["Rating"].dropna()

    plt.figure(figsize=(8,5))
    ratings.plot(kind="hist", bins=10)

    plt.title("Company Ratings Distribution")
    plt.xlabel("Rating")

    plt.tight_layout()

    plt.savefig("reports/company_ratings.png")

    plt.close()

print("All Reports Generated Successfully")