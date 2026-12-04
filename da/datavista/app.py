import streamlit as st

st.set_page_config(
    page_title="DATAVISTA",
    page_icon="assets/datavista_favicon.png",
    layout="wide"
)

st.title("DATAVISTA")
st.subheader("Data Analytics & Exploration Workbench")

st.write("From Raw Data to Clear Insights.")

st.success("Application initialized successfully!")

st.info("Data ingestion module is coming soon.")

st.divider()
st.caption("DATAVISTA • From Raw Data to Clear Insights.")

st.markdown(
    "### Welcome to DATAVISTA 📊"
)
st.write(
    "Your workspace for exploring data, "
    "discovering patterns, and uncovering insights."
)
st.subheader("Coming Soon")

st.markdown("""
- 📂 Data Upload & Preview
- 📊 Interactive Visualizations
- 🔍 Automated Exploratory Data Analysis
- 📈 Advanced Statistical Analysis
""")

st.subheader("Explore Your Data. Discover Insights.")

st.write(
    """
    DATAVISTA is a Data Analytics & Exploration Workbench
    designed to help you inspect datasets, perform statistical
    analysis, visualize patterns, and generate meaningful insights.
    """
)

st.subheader("What You Can Do with DATAVISTA")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📂 Data Exploration")
    st.write("Upload, inspect, and understand your datasets.")

with col2:
    st.markdown("### 📊 Data Visualization")
    st.write("Discover patterns through interactive charts.")

with col3:
    st.markdown("### 🔍 Automated EDA")
    st.write("Explore statistics and identify data quality issues.")
