import pandas as pd

df = pd.read_csv("data/netflix_cleaned.csv")

# Summary statistics
print("\nMovies vs TV Shows:")
print(df['type'].value_counts())

print("\nTop Release Years:")
print(df['release_year'].value_counts().head(10))

print("\nTop Countries:")
print(df['country'].value_counts().head(10))

print("\nTop Genres:")
genre_count = df['listed_in'].str.split(',').explode().str.strip().value_counts()
print(genre_count.head(10))
print("\nDuration Statistics:")