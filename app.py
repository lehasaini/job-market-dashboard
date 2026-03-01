import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Job Market Dashboard", layout="wide")

# ---- Theme Toggle ----
theme_choice = st.sidebar.selectbox(
    "Select Theme",
    ["Light", "Dark"]
)

if theme_choice == "Dark":
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #0E1117;
            color: white;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

st.title("📊 Job Market Analytics Dashboard")

# Load dataset
uploaded_file = st.sidebar.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("data/jobs.csv")

# ---- Sidebar Filters ----
st.sidebar.header("Filter Options")

selected_role = st.sidebar.multiselect(
    "Select Role",
    options=df["Role"].unique(),
    default=df["Role"].unique()
)

selected_location = st.sidebar.multiselect(
    "Select Location",
    options=df["Location"].unique(),
    default=df["Location"].unique()
)

selected_experience = st.sidebar.multiselect(
    "Select Experience Level",
    options=df["Experience"].unique(),
    default=df["Experience"].unique()
)

# Apply filters
filtered_df = df[
    (df["Role"].isin(selected_role)) &
    (df["Location"].isin(selected_location)) &
    (df["Experience"].isin(selected_experience))
]

# ---- KPI Metrics ----
col1, col2, col3 = st.columns(3)

col1.metric("Total Jobs", len(filtered_df))
col2.metric("Average Salary", f"₹{filtered_df['Salary'].mean():,.0f}")
col3.metric("Highest Salary", f"₹{filtered_df['Salary'].max():,.0f}")

st.divider()

# ---- Salary by Role ----
st.subheader("Average Salary by Role")
role_salary = filtered_df.groupby("Role")["Salary"].mean().reset_index()

fig1 = px.bar(
    role_salary,
    x="Role",
    y="Salary",
    color="Role",
    title="Average Salary by Role",
    text_auto=True,
    template="plotly_dark" if theme_choice == "Dark" else "plotly"
)

st.plotly_chart(fig1, use_container_width=True)
# ---- Salary by Experience ----
st.subheader("Average Salary by Experience Level")

exp_salary = filtered_df.groupby("Experience")["Salary"].mean().reset_index()

fig_exp = px.bar(
    exp_salary,
    x="Experience",
    y="Salary",
    color="Experience",
    title="Salary Comparison by Experience",
    text_auto=True,
    template="plotly_dark" if theme_choice == "Dark" else "plotly"
)

st.plotly_chart(fig_exp, use_container_width=True)

# ---- Jobs by Location ----
st.subheader("Job Count by Location")
location_count = filtered_df["Location"].value_counts().reset_index()
location_count.columns = ["Location", "Count"]

fig2 = px.bar(
    location_count,
    x="Location",
    y="Count",
    color="Location",
    title="Job Distribution by Location",
    text_auto=True,
    template="plotly_dark" if theme_choice == "Dark" else "plotly"
)

st.plotly_chart(fig2, use_container_width=True)

# ---- Top Skills ----
st.subheader("Top Skills in Demand")
skill_count = filtered_df["Skill"].value_counts().reset_index()
skill_count.columns = ["Skill", "Count"]

fig3 = px.bar(
    skill_count,
    x="Skill",
    y="Count",
    color="Skill",
    title="Top Skills in Demand",
    text_auto=True,
    template="plotly_dark" if theme_choice == "Dark" else "plotly"
)

st.plotly_chart(fig3, use_container_width=True)

# ---- Data Preview ----
st.subheader("Filtered Dataset Preview")
st.dataframe(filtered_df)