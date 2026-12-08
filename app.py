
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROFESSIONAL CSS DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #F3F6FC;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #142D4E !important;
}

p, label {
    color: #475569;
}

[data-testid="stSidebar"] {
    background: #142D4E;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #142D4E !important;
}

[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #17365D !important;
    font-weight: 700;
}

div[data-testid="stPlotlyChart"] {
    background: white;
    padding: 12px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

.stButton button, .stDownloadButton button {
    background: #2563EB;
    color: white;
    border-radius: 8px;
    border: none;
}

.stButton button:hover, .stDownloadButton button:hover {
    background: #1D4ED8;
    color: white;
}

hr {
    border-color: #DCE5F0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("StudentsPerformance.csv")

df = load_data()


# ==========================================
# HEADER
# ==========================================

st.title("🎓 Student Performance Analytics")

st.markdown("""
Explore student examination results through interactive
charts, filters, and performance analysis.
""")

st.markdown("---")


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🎛️ Dashboard Controls")
st.sidebar.markdown("Filter your student records below.")

gender = st.sidebar.multiselect(
    "Gender",
    options=sorted(df["gender"].dropna().unique()),
    default=sorted(df["gender"].dropna().unique())
)

lunch = st.sidebar.multiselect(
    "Lunch Type",
    options=sorted(df["lunch"].dropna().unique()),
    default=sorted(df["lunch"].dropna().unique())
)

preparation = st.sidebar.multiselect(
    "Test Preparation",
    options=sorted(df["test preparation course"].dropna().unique()),
    default=sorted(df["test preparation course"].dropna().unique())
)

race = st.sidebar.multiselect(
    "Race / Ethnicity",
    options=sorted(df["race/ethnicity"].dropna().unique()),
    default=sorted(df["race/ethnicity"].dropna().unique())
)

# Apply filters

filtered_df = df[
    (df["gender"].isin(gender)) &
    (df["lunch"].isin(lunch)) &
    (df["test preparation course"].isin(preparation)) &
    (df["race/ethnicity"].isin(race))
]

st.sidebar.markdown("---")
st.sidebar.caption("Student Performance Dashboard")


# ==========================================
# CHECK FILTERED DATA
# ==========================================

if filtered_df.empty:
    st.warning("No records found. Please change your filters.")
    st.stop()


# ==========================================
# KPI CARDS
# ==========================================

st.subheader("📊 Performance Overview")

total_students = len(filtered_df)
avg_math = filtered_df["math score"].mean()
avg_reading = filtered_df["reading score"].mean()
avg_writing = filtered_df["writing score"].mean()

c1, c2, c3, c4 = st.columns(4)

c1.metric("👨‍🎓 Total Students", f"{total_students:,}")
c2.metric("📘 Average Math", f"{avg_math:.1f}/100")
c3.metric("📖 Average Reading", f"{avg_reading:.1f}/100")
c4.metric("✍️ Average Writing", f"{avg_writing:.1f}/100")

st.markdown("---")


# ==========================================
# CHART 1: SUBJECT PERFORMANCE
# ==========================================

st.subheader("📈 Subject Performance")

subject_data = pd.DataFrame({
    "Subject": ["Math", "Reading", "Writing"],
    "Average Score": [
        avg_math,
        avg_reading,
        avg_writing
    ]
})

fig1 = px.bar(
    subject_data,
    x="Subject",
    y="Average Score",
    color="Subject",
    text_auto=".1f",
    color_discrete_sequence=[
        "#2563EB",
        "#06B6D4",
        "#8B5CF6"
    ],
    title="Average Score Across All Subjects"
)

fig1.update_traces(
    textposition="outside",
    marker_line_width=0
)

fig1.update_layout(
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(color="#334155"),
    yaxis=dict(range=[0, 110], title="Average Marks"),
    xaxis_title="Subject",
    showlegend=False,
    margin=dict(t=65, b=35)
)

st.plotly_chart(fig1, use_container_width=True)


# ==========================================
# CHART 2: GENDER COMPARISON
# ==========================================

st.subheader("👥 Gender Performance Comparison")

gender_data = filtered_df.groupby("gender")[
    ["math score", "reading score", "writing score"]
].mean().reset_index()

gender_data = gender_data.melt(
    id_vars="gender",
    var_name="Subject",
    value_name="Average Score"
)

fig2 = px.bar(
    gender_data,
    x="gender",
    y="Average Score",
    color="Subject",
    barmode="group",
    color_discrete_sequence=[
        "#2563EB",
        "#06B6D4",
        "#F59E0B"
    ],
    title="Average Marks by Gender"
)

fig2.update_layout(
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(color="#334155"),
    yaxis=dict(range=[0, 100]),
    xaxis_title="Gender",
    yaxis_title="Average Score",
    margin=dict(t=65, b=35)
)

st.plotly_chart(fig2, use_container_width=True)


# ==========================================
# CHART 3: MATH SCORE DISTRIBUTION
# ==========================================

st.subheader("📊 Math Score Distribution")

fig3 = px.histogram(
    filtered_df,
    x="math score",
    nbins=15,
    color_discrete_sequence=["#2563EB"],
    title="How Students Scored in Mathematics"
)

fig3.update_layout(
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(color="#334155"),
    xaxis_title="Math Marks",
    yaxis_title="Number of Students",
    margin=dict(t=65, b=35)
)

st.plotly_chart(fig3, use_container_width=True)


# ==========================================
# CHART 4: READING VS WRITING
# ==========================================

st.subheader("🔵 Reading vs Writing Analysis")

fig4 = px.scatter(
    filtered_df,
    x="reading score",
    y="writing score",
    color="gender",
    hover_data=[
        "math score",
        "race/ethnicity"
    ],
    color_discrete_sequence=[
        "#2563EB",
        "#F59E0B"
    ],
    title="Relationship Between Reading and Writing Scores"
)

fig4.update_layout(
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(color="#334155"),
    xaxis=dict(title="Reading Marks", range=[0, 105]),
    yaxis=dict(title="Writing Marks", range=[0, 105]),
    margin=dict(t=65, b=35)
)

st.plotly_chart(fig4, use_container_width=True)


# ==========================================
# STUDENT DATA TABLE
# ==========================================

st.markdown("---")

st.subheader("📋 Student Records")

st.write(
    f"Showing {len(filtered_df)} student records"
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=350
)


# ==========================================
# DOWNLOAD DATASET
# ==========================================

st.markdown("---")

st.subheader("📥 Download Your Data")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Student Data",
    data=csv,
    file_name="student_performance_filtered.csv",
    mime="text/csv"
)


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    "<center>🎓 Student Performance Analytics | "
    "Built with Python, Pandas, Plotly & Streamlit</center>",
    unsafe_allow_html=True
)
