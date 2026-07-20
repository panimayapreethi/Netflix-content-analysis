import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_titles.csv")
print(df.isnull().sum())
# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Check the dataset size after removing duplicates
print(df.shape)
# Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")
df["date_added"] = pd.to_datetime(df["date_added"], format="mixed")
print(df.dtypes)

print(df["type"].value_counts())
counts = df["type"].value_counts()
plt.bar(counts.index, counts.values)
plt.title("Netflix Content Distribution")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.savefig("content_distribution.png")
plt.show()

top_countries = df["country"].value_counts().head(10)

print(top_countries)
plt.figure(figsize=(10,5))

plt.bar(top_countries.index, top_countries.values)

plt.title("Top 10 Countries by Netflix Content")

plt.xlabel("Country")

plt.ylabel("Number of Titles")

plt.xticks(rotation=45)

plt.savefig("top_10_countries.png")
plt.show()