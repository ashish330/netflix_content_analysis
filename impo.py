import pandas as pd
import mysql.connector

# Read CSV file
df = pd.read_csv(r"C:\Users\samss\Downloads\netflix_titles.csv")
df = df.astype(object).where(pd.notnull(df), None)

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ashish@150",
    database="netflix_project"
)

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS netflix_titles (
    show_id VARCHAR(20),
    type VARCHAR(20),
    title TEXT,
    director TEXT,
    cast TEXT,
    country TEXT,
    date_added TEXT,
    release_year INT,
    rating VARCHAR(20),
    duration VARCHAR(20),
    listed_in TEXT,
    description TEXT
)
""")

# Insert query
query = """
INSERT INTO netflix_titles (
    show_id, type, title, director, cast,
    country, date_added, release_year,
    rating, duration, listed_in, description
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# Insert rows
for row in df.itertuples(index=False):
    cursor.execute(query, tuple(row))

# Commit changes
conn.commit()

print("Data Imported Successfully!")
print("Total Rows Imported:", len(df))

# Close connection
cursor.close()
conn.close()
