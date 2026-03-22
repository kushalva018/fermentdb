import streamlit as st
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("fermentdb.sqlite", check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS fermentation(
    microorganism TEXT,
    product TEXT,
    fermentation_type TEXT,
    metabolite TEXT
)
""")

# Insert data
data = [
("Saccharomyces cerevisiae","Bread","Alcoholic fermentation","Ethanol"),
("Saccharomyces cerevisiae","Beer","Alcoholic fermentation","Ethanol"),
("Lactobacillus plantarum","Kimchi","Lactic acid fermentation","Lactic acid"),
("Lactobacillus bulgaricus","Yogurt","Lactic acid fermentation","Lactic acid"),
("Streptococcus thermophilus","Yogurt","Lactic acid fermentation","Lactic acid"),
("Acetobacter aceti","Vinegar","Acetic acid fermentation","Acetic acid"),
("Aspergillus oryzae","Soy sauce","Koji fermentation","Enzymes"),
("Penicillium roqueforti","Blue cheese","Mold fermentation","Flavor compounds"),
("Bacillus subtilis","Natto","Alkaline fermentation","Polyglutamic acid"),
("Leuconostoc mesenteroides","Sauerkraut","Lactic acid fermentation","Lactic acid")
]

cursor.execute("DELETE FROM fermentation")  # avoid duplicates
cursor.executemany("INSERT INTO fermentation VALUES(?,?,?,?)", data)
conn.commit()

# UI
st.title("🧫 FermentDB: Microbial Fermentation Database")
st.write("A bioinformatics mini-project showing microorganisms involved in food fermentation.")

# Filter
fermentation_filter = st.selectbox(
    "Filter by Fermentation Type",
    ["All","Alcoholic fermentation","Lactic acid fermentation","Acetic acid fermentation","Koji fermentation","Mold fermentation","Alkaline fermentation"]
)

# Search
search = st.text_input("🔍 Search microorganism or fermented food")

query = "SELECT * FROM fermentation WHERE 1=1"

if search:
    query += f" AND (microorganism LIKE '%{search}%' OR product LIKE '%{search}%')"

if fermentation_filter != "All":
    query += f" AND fermentation_type = '{fermentation_filter}'"

df = pd.read_sql_query(query, conn)

# Display results
if not df.empty:
    st.success(f"Found {len(df)} results")
    st.dataframe(df)

    st.subheader("🔗 NCBI Links")
    for microbe in df['microorganism']:
        link = f"https://www.ncbi.nlm.nih.gov/search/all/?term={microbe}"
        st.write(f"{microbe}: {link}")

else:
    st.error("No results found")

# Show full DB
st.subheader("📊 View Complete Database")
if st.button("Show all fermentation microbes"):
    df_all = pd.read_sql_query("SELECT * FROM fermentation", conn)
    st.dataframe(df_all)

# Download feature (EXTRA MARKS 🔥)
st.subheader("⬇ Download Data")
csv = df.to_csv(index=False)
st.download_button("Download as CSV", csv, "fermentation_data.csv")

# Footer
st.write("🚀 Created using Streamlit + SQLite (Mini Bioinformatics Project)")