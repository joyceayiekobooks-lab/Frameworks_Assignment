import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title of the web app
st.title("COVID-19 Research Data Explorer 🧬")

# Load the dataset
@st.cache_data
def load_data():
    data = pd.read_csv("metadata.csv")
    return data

data = load_data()

st.subheader("Dataset Preview")
st.write(data.head())

# Display basic information
st.subheader("Basic Statistics")
st.write(f"Total records: {len(data)}")
st.write("Columns available:", list(data.columns))

# Filter by year
st.subheader("Publications Over Time")
if "publish_time" in data.columns:
    data["publish_time"] = pd.to_datetime(data["publish_time"], errors='coerce')
    data["year"] = data["publish_time"].dt.year
    year_counts = data["year"].value_counts().sort_index()

    fig, ax = plt.subplots()
    ax.plot(year_counts.index, year_counts.values)
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Publications")
    ax.set_title("Publications by Year")
    st.pyplot(fig)
else:
    st.warning("Column 'publish_time' not found in dataset.")

# Show top journals
st.subheader("Top Journals")
if "journal" in data.columns:
    top_journals = data["journal"].value_counts().head(10)
    st.bar_chart(top_journals)
else:
    st.warning("Column 'journal' not found in dataset.")

# Show top authors
st.subheader("Top Authors")
if "authors" in data.columns:
    top_authors = data["authors"].value_counts().head(10)
    st.bar_chart(top_authors)
else:
    st.warning("Column 'authors' not found in dataset.")

st.markdown("### 💡 Tip:")
st.info("You can edit this app to explore other insights such as keyword trends or topic modeling!")
