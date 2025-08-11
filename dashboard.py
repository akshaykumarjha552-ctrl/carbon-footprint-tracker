import streamlit as st
import pandas as pd
import mysql.connector
import altair as alt

# MySQL connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ap032005#",  # replace with your MySQL password
        database="carbon_tracker"
    )

# Load data from MySQL
def load_data():
    conn = get_connection()
    query = "SELECT * FROM footprint_data"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

st.title("🌱 Carbon Footprint Tracker")

df = load_data()

# Show raw data
st.subheader("📊 Raw Data")
st.write(df)

# Total CO₂ by category
st.subheader("💨 CO₂ Emissions by Category")
category_chart = alt.Chart(df).mark_bar().encode(
    x="category",
    y="sum(co2_kg)",
    color="category"
)
st.altair_chart(category_chart, use_container_width=True)

# CO₂ over time
st.subheader("📅 CO₂ Emissions Over Time")
time_chart = alt.Chart(df).mark_line(point=True).encode(
    x="date",
    y="sum(co2_kg)",
    color="category"
)
st.altair_chart(time_chart, use_container_width=True)
