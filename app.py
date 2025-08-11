import mysql.connector
import pandas as pd
from config import DB_CONFIG

# Connect to MySQL
conn = mysql.connector.connect(**DB_CONFIG)
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS footprint_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    activity VARCHAR(255),
    emissions FLOAT
)
""")

# Example dataset
data = [
    ("Car travel (km)", 4.6),
    ("Electricity usage (kWh)", 0.92),
    ("Meat consumption (kg)", 27.0)
]

# Insert data
cursor.executemany("INSERT INTO footprint_data (activity, emissions) VALUES (%s, %s)", data)
conn.commit()

print("✅ Data inserted into MySQL successfully.")

# Fetch and display data
df = pd.read_sql("SELECT * FROM footprint_data", conn)
print(df)

conn.close()
