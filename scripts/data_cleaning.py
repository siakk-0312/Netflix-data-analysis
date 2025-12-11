import pandas as pd

# Load data
df = pd.read_csv("Data/netflix_titles.csv")

# Handle missing values
df = df.fillna("Unknown")

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Extract duration in minutes or seasons
def extract_duration(d):
    try:
        return int(d.split()[0])
    except:
        return None

df['duration_int'] = df['duration'].apply(extract_duration)

# Save cleaned file
df.to_csv("data/netflix_cleaned.csv", index=False)

print("Data Cleaning Completed. File saved as netflix_cleaned.csv")
