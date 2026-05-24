import pandas as pd
import mysql.connector
import warnings
warnings.filterwarnings("ignore")

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ashish@150",
    database="netflix_project"
)

# SQL query
query = "SELECT * FROM netflix_titles"

# Read data from MySQL
df = pd.read_sql(query, conn)

# Display first rows
print(df.head())

print(df.shape)

print(df.columns)

print(df.info())

# Fill missing values

df["director"] = df["director"].fillna("Unknown")

df["country"] = df["country"].fillna("Unknown")

df["cast"] = df["cast"].fillna("Not Available")

df["rating"] = df["rating"].fillna("Not Rated")

df["date_added"] = df["date_added"].fillna("Not given")

df["duration"] = df["duration"].fillna("Not Available")

print(df.isnull().sum())

print(df["type"].value_counts())


#VISUALIZATION
#MOVIES VS TV SHOWS HORIZONTAL BAR
import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
df["type"].value_counts().plot(kind='barh')
plt.title("Movies vs TV shows")
plt.ylabel("Content type")
plt.xlabel("Count")
plt.show()

# TOP 10 COUNTRIES PRODUCING CONTENT HORIZONTAL BAR
print(df["country"].value_counts().head(10))
df["country"].value_counts().head(10).plot(kind="barh")
plt.title("Top 10 Countries Producing Content")
plt.ylabel("Country")
plt.xlabel("Number of Titles")
plt.show()

# CONTENT RELEASE TREND LINE GRAPH
df["release_year"].value_counts().sort_index().plot()
plt.title("Content Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Releases")
plt.show()

#TOP RATINGS BAR HORIZONTAL
print(df["rating"].value_counts())
df["rating"].value_counts().head(10).plot(kind="barh")
plt.title("Top Ratings")
plt.ylabel("Ratings")
plt.xlabel("Count")
plt.show()

#TOP GENRES BAR HORIZONTAL
df["listed_in"].value_counts().head(10).plot(kind="barh")
plt.title("Top Genres")
plt.ylabel("Genre")
plt.xlabel("Count")
plt.yticks(rotation=45, fontsize=8)
plt.tight_layout()
plt.show()
