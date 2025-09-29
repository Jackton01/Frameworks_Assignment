import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load data
df = pd.read_csv("metadata.csv")
df = df.dropna(subset=["publish_time"])
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research metadata interactively")

# Year filter
years = st.slider("Select year range", 2015, 2025, (2019, 2021))
filtered = df[(df["year"] >= years[0]) & (df["year"] <= years[1])]

# Show sample data
st.subheader("Sample Data")
st.write(filtered[["title", "publish_time", "journal"]].head())

# Plot publications per year
st.subheader("Publications per Year")
year_counts = filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
ax.set_title("Publications per Year")
st.pyplot(fig)

# Top journals
st.subheader("Top Journals")
top_journals = filtered["journal"].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
ax.set_title("Top Journals Publishing COVID-19 Research")
st.pyplot(fig)

# Word cloud
st.subheader("Word Cloud of Paper Titles")
text = " ".join(filtered["title"].dropna().astype(str))
wc = WordCloud(width=800, height=400, background_color="white").generate(text)
fig, ax = plt.subplots()
ax.imshow(wc, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)
