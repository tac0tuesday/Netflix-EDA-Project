import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# -------------------------
# Basic Exploration
# -------------------------
print(df.head())
print(df.shape)
print(df.info())

# Missing values
print(df.isnull().sum())

# -------------------------
# Visualization Setup
# -------------------------
sns.set(style="whitegrid")

# Movies vs TV Shows
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="type")
plt.title("Movies vs TV Shows")
plt.show()

# Top 10 Countries
plt.figure(figsize=(8, 5))
df["country"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Countries")
plt.xticks(rotation=45)
plt.show()

# Ratings distribution
plt.figure(figsize=(8, 5))
df["rating"].value_counts().plot(kind="bar")
plt.title("Ratings Distribution")
plt.xticks(rotation=45)
plt.show()

# Content over years
plt.figure(figsize=(10, 5))
df["release_year"].value_counts().sort_index().plot()
plt.title("Content Released Over Years")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()
