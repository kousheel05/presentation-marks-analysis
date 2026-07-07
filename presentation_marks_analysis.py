import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Presentation Marks Analysis", layout="wide")

st.title("📊 Presentation Marks Analysis Dashboard")

# Load Data
df = pd.read_csv("Presentation-TASK - Sheet1.csv")
df = df.iloc[1:].reset_index(drop=True)

# Clean Column Names
df.columns = df.columns.str.strip()

# Convert Marks Columns to Numeric
df["Technical knowledge"] = pd.to_numeric(df["Technical knowledge"], errors="coerce")
df["Communication"] = pd.to_numeric(df["Communication"], errors="coerce")
df["Attrire"] = pd.to_numeric(df["Attrire"], errors="coerce")

# Remove Missing Values
df = df.dropna(subset=[
    "Technical knowledge",
    "Communication",
    "Attrire"
])

# Total Marks
df["Total Marks"] = (
    df["Technical knowledge"] +
    df["Communication"] +
    df["Attrire"]
)

st.header("Dataset Preview")
st.dataframe(df)

# Summary
st.header("Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(df))
col2.metric("Highest Marks", int(df["Total Marks"].max()))
col3.metric("Lowest Marks", int(df["Total Marks"].min()))
col4.metric("Average Marks", round(df["Total Marks"].mean(), 2))

# Top Students
top_total = df.sort_values("Total Marks", ascending=False).head(5)
top_technical = df.sort_values("Technical knowledge", ascending=False).head(5)
top_communication = df.sort_values("Communication", ascending=False).head(5)
top_attire = df.sort_values("Attrire", ascending=False).head(5)

st.header("Top 5 Students - Total Marks")
st.dataframe(top_total[["UID","Participant Name","Total Marks"]])

fig = px.bar(
    top_total,
    x="Participant Name",
    y="Total Marks",
    color="Total Marks",
    text="Total Marks",
    title="Top 5 Students by Total Marks"
)

st.plotly_chart(fig, use_container_width=True)

st.header("Top 5 Students - Technical Knowledge")

st.dataframe(top_technical[["UID","Participant Name","Technical knowledge"]])

fig = px.bar(
    top_technical,
    x="Participant Name",
    y="Technical knowledge",
    color="Technical knowledge",
    text="Technical knowledge",
    title="Top 5 Students in Technical Knowledge"
)

st.plotly_chart(fig, use_container_width=True)

st.header("Top 5 Students - Communication")

st.dataframe(top_communication[["UID","Participant Name","Communication"]])

fig = px.bar(
    top_communication,
    x="Participant Name",
    y="Communication",
    color="Communication",
    text="Communication",
    title="Top 5 Students in Communication"
)

st.plotly_chart(fig, use_container_width=True)

st.header("Top 5 Students - Attire")

st.dataframe(top_attire[["UID","Participant Name","Attrire"]])

fig = px.bar(
    top_attire,
    x="Participant Name",
    y="Attrire",
    color="Attrire",
    text="Attrire",
    title="Top 5 Students in Attire"
)

st.plotly_chart(fig, use_container_width=True)

st.header("Distribution of Total Marks")

fig = px.histogram(
    df,
    x="Total Marks",
    nbins=10,
    title="Distribution of Total Marks"
)

st.plotly_chart(fig, use_container_width=True)

# Download Updated Dataset
output_file = "Presentation_Marks_Updated.xlsx"
df.to_excel(output_file, index=False)

with open(output_file, "rb") as file:
    st.download_button(
        label="📥 Download Updated Dataset",
        data=file,
        file_name="Presentation_Marks_Updated.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
