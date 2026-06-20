import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# First look
print(df.head())
print(df.shape)
print(df.info())

# Missing values
print(df.isnull().sum())

# Movies vs TV Shows
sns.countplot(data=df, x='type')
plt.title("Movies vs TV Shows")
plt.show()

df['country'].value_counts().head(10).plot(kind='bar')
plt.title("Top Countries")
plt.show()

df['rating'].value_counts().plot(kind='bar')
plt.title("Ratings")
plt.show()

df['release_year'].value_counts().sort_index().plot()
plt.title("Content Over Years")
plt.show()