# Streamlit App for CORD-19 Metadata Analysis

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("CORD-19 Research Metadata Explorer")
st.write("This app provides a simple overview of COVID-19 research papers from the CORD-19 dataset.")

@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df = df[['title', 'abstract', 'authors', 'journal', 'publish_time']]
    df = df.dropna(subset=['title', 'publish_time'])
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df = df.dropna(subset=['publish_time'])
    return df

df = load_data()

st.subheader("Sample of Data")
st.dataframe(df.head(10))

st.subheader("Publications per Year")
pubs_per_year = df['publish_time'].dt.year.value_counts().sort_index()
fig, ax = plt.subplots()
pubs_per_year.plot(kind="bar", ax=ax)
ax.set_title("Number of Publications per Year")
st.pyplot(fig)

st.subheader("Top Journals")
top_journals = df['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
ax.set_title("Top 10 Journals")
st.pyplot(fig)

st.subheader("Abstract Length Distribution")
df['abstract_length'] = df['abstract'].dropna().apply(lambda x: len(x.split()))
fig, ax = plt.subplots()
sns.histplot(df['abstract_length'], bins=50, kde=True, ax=ax)
ax.set_title("Distribution of Abstract Lengths")
st.pyplot(fig)
