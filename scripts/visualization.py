import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/netflix_cleaned.csv")

sns.set(style="whitegrid")

# Movies vs TV Shows
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="type")
plt.title("Movies vs TV Shows")
plt.savefig("visuals/type_distribution.png")


# Release year trend
plt.figure(figsize=(10,6))
df['release_year'].value_counts().sort_index().plot()
plt.title("Content Release Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Count")
plt.savefig("visuals/release_year_trend.png")


# Top Genres
genres = df['listed_in'].str.split(',').explode().str.strip()
plt.figure(figsize=(10,6))
genres.value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Genres")
plt.savefig("visuals/genre_count.png")


# Top 10 countries
plt.figure(figsize=(10,6))
df['country'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Countries Producing Netflix Content")
plt.savefig("visuals/country_top10.png")


# Duration distribution
plt.figure(figsize=(10,6))
df[df['type']=="Movie"]['duration_int'].plot.hist(bins=20)
plt.title("Movie Duration Distribution")
plt.xlabel("Duration (minutes)")
plt.savefig("visuals/duration_distribution.png")

print("Visualizations generated and saved in visuals folder.")
