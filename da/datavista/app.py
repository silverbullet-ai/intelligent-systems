import streamlit as st


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="DATAVISTA",
    page_icon="assets/datavista_favicon.png",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM APPLICATION STYLING
# =========================================================


def apply_custom_style():

    st.markdown("""
        <style>

        /* =====================================
           GLOBAL APPLICATION
        ===================================== */

        .stApp {
            background:
                radial-gradient(
                    circle at 50% 0%,
                    rgba(0, 240, 255, 0.07),
                    transparent 40%
                ),
                linear-gradient(
                    135deg,
                    #050B1C 0%,
                    #0B1733 55%,
                    #080F25 100%
                );

            color: #DCEBFF;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1250px;
        }


        /* =====================================
           TYPOGRAPHY
        ===================================== */

        h1, h2, h3, h4 {
            color: #EAF6FF !important;
            font-weight: 600 !important;
        }

        h2, h3 {
            text-shadow:
                0 0 12px rgba(0, 240, 255, 0.08);
        }

        p, li {
            color: #B8C9E5;
        }


        /* =====================================
           SIDEBAR
        ===================================== */

        [data-testid="stSidebar"] {
            background: #050B1C;
            border-right: 1px solid
                rgba(0, 240, 255, 0.22);
        }

        [data-testid="stSidebar"] p {
            color: #AFC5E5;
        }

        [data-testid="stSidebar"] [aria-current="page"] {
            background: linear-gradient(
                90deg,
                rgba(0, 240, 255, 0.20),
                rgba(22, 139, 255, 0.08)
            );

            border-left: 3px solid #00F0FF;
            border-radius: 6px;
        }


        /* =====================================
           DIVIDERS
        ===================================== */

        hr {
            border: none;
            height: 1px;

            background: linear-gradient(
                90deg,
                transparent,
                rgba(0, 240, 255, 0.65),
                rgba(168, 85, 247, 0.45),
                transparent
            );

            margin-top: 28px;
            margin-bottom: 28px;
        }


        /* =====================================
           FEATURE CARDS
        ===================================== */

        .feature-card {
            background: linear-gradient(
                145deg,
                rgba(15, 34, 68, 0.92),
                rgba(7, 17, 39, 0.96)
            );

            border: 1px solid
                rgba(0, 240, 255, 0.24);

            border-radius: 14px;

            padding: 24px 20px;

            height: 220px;
            box-sizing: border-box;

            display: flex;
            flex-direction: column;

            position: relative;
            overflow: hidden;

            transition: all 0.3s ease;
        }

        .feature-card::before {
            content: "";
            position: absolute;

            top: 0;
            left: 0;

            width: 100%;
            height: 2px;

            background: linear-gradient(
                90deg,
                transparent,
                #00F0FF,
                #168BFF,
                transparent
            );

            opacity: 0.7;
        }

        .feature-card:hover {
            transform: translateY(-5px);

            border-color: #00F0FF;

            box-shadow:
                0 0 12px rgba(0, 240, 255, 0.12),
                0 0 30px rgba(0, 240, 255, 0.08);
        }

        .feature-card h4 {
            color: #00F0FF !important;
            margin-bottom: 14px;

            text-shadow:
                0 0 12px rgba(0, 240, 255, 0.25);
        }

        .feature-card p {
            color: #B8C9E5;
            font-size: 14px;
            line-height: 1.7;
        }


        /* =====================================
           BUTTONS
        ===================================== */

        .stButton > button {
            background: linear-gradient(
                100deg,
                #087FAE,
                #0874D1
            );

            color: #FFFFFF;
            border: 1px solid #00F0FF;
            border-radius: 8px;

            transition: all 0.3s ease;
        }

        .stButton > button:hover {
            background: linear-gradient(
                100deg,
                #00AFCB,
                #168BFF
            );

            border-color: #00F0FF;

            box-shadow:
                0 0 14px rgba(0, 240, 255, 0.35);
        }


        /* =====================================
           INPUT FIELDS
        ===================================== */

        [data-baseweb="input"],
        [data-baseweb="select"] {
            background-color: #0B1733;
            border-color: rgba(0, 240, 255, 0.25);
        }


        /* =====================================
           ALERTS
        ===================================== */

        [data-testid="stAlert"] {
            background: rgba(0, 240, 255, 0.06);

            border: 1px solid
                rgba(0, 240, 255, 0.25);

            border-radius: 10px;
        }


        /* =====================================
           DATAFRAMES
        ===================================== */

        [data-testid="stDataFrame"] {
            border: 1px solid
                rgba(0, 240, 255, 0.20);

            border-radius: 10px;
            overflow: hidden;
        }


        /* =====================================
           FOOTER
        ===================================== */

        .datavista-footer {
            text-align: center;

            color: #7186AB;
            font-size: 13px;

            letter-spacing: 1px;

            padding-top: 16px;
        }

        </style>
    """, unsafe_allow_html=True)


# =========================================================
# HOME PAGE
# =========================================================

def home_page():

  

    # -----------------------------------------
    # Hero Section
    # -----------------------------------------

    col1, col2, col3 = st.columns(3)

    with col2:
        st.image(
            "assets/datavista_logo.png",
            width=400
        )

    st.markdown(
        """
        <div style="text-align: center;">
        <p style="color: #00D9F5;
                  font-size: 17px;
                  letter-spacing: 2px;
                  font-weight: 500;">
            FROM RAW DATA TO CLEAR INSIGHTS.
        </p><p style="color: #91A7CA;
                       font-size: 13px;
                       letter-spacing: 2px;">
            DATA ANALYTICS &amp; EXPLORATION WORKBENCH
        </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # Welcome Section
    st.markdown("### Welcome to DATAVISTA")

    st.write(
        """
        Your workspace for exploring data, discovering patterns,
        and uncovering meaningful insights.
        """
    )

    # About DATAVISTA
    st.markdown("### Explore Your Data. Discover Insights.")

    st.write(
        """
        DATAVISTA is a Data Analytics & Exploration Workbench
        designed to help you inspect datasets, perform statistical
        analysis, visualize patterns, and generate meaningful reports.
        """
    )

    st.divider()

    # Features Section
    st.markdown("### What You Can Do with DATAVISTA")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="feature-card">
                <h4>📂 Data Exploration</h4>
                <p>
                    Upload, inspect, and understand your datasets.
                    Examine columns, missing values, duplicates,
                    and data quality.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="feature-card">
                <h4>📊 Data Visualization</h4>
                <p>
                    Discover patterns and relationships through
                    interactive charts and visual representations.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="feature-card">
                <h4>🔍 Automated EDA</h4>
                <p>
                    Explore descriptive statistics, distributions,
                    categorical summaries, and automated insights.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    # Workspace Section
    st.markdown("### Your Analytical Workspace")

    st.info(
        "Select a section from the sidebar to start exploring."
    )

    # Footer
    st.markdown(
        """
        <div class="datavista-footer">
            DATAVISTA &nbsp; | &nbsp;
            From Raw Data to Clear Insights.
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# DATA EXPLORER PAGE
# =========================================================

def data_explorer_page():

    st.title("📂 Data Explorer")

    st.write(
        "Upload, inspect, and understand your datasets."
    )

    st.info(
        "Data ingestion functionality will be integrated here."
    )


# =========================================================
# DATA ANALYSIS PAGE
# =========================================================

def data_analysis_page():

    st.title("🧮 Data Analysis")

    st.write(
        "Perform statistical calculations and analyze your data."
    )

    st.info(
        "Statistical analysis functionality will be integrated here."
    )


# =========================================================
# VISUALIZATIONS PAGE
# =========================================================

def visualizations_page():

    st.title("📊 Visualizations")

    st.write(
        "Create interactive visualizations to discover patterns."
    )

    st.info(
        "Interactive visualization functionality will be integrated here."
    )


# =========================================================
# ADVANCED ANALYSIS PAGE
# =========================================================

def advanced_analysis_page():

    st.title("📈 Advanced Analysis")

    st.write(
        "Explore advanced statistical techniques and relationships."
    )

    st.info(
        "Advanced statistical analysis will be integrated here."
    )


# =========================================================
# EXPLORATORY DATA ANALYSIS PAGE
# =========================================================

def eda_page():

    st.title("🔍 Exploratory Data Analysis")

    st.write(
        "Understand your dataset through automated exploratory analysis."
    )

    st.info(
        "Automated EDA functionality will be integrated here."
    )


# =========================================================
# REPORTS & DOWNLOADS PAGE
# =========================================================

def reports_page():

    st.title("📑 Reports & Downloads")

    st.write(
        "Generate analytical reports and export your results."
    )

    st.info(
        "Reporting and export functionality will be integrated here."
    )


# =========================================================
# APPLICATION INITIALIZATION
# =========================================================

apply_custom_style()


# =========================================================
# APPLICATION NAVIGATION
# =========================================================

pages = {

    "Workspace": [
        st.Page(
            home_page,
            title="Home",
            icon="🏠",
            default=True
        )
    ],

    "Data Operations": [
        st.Page(
            data_explorer_page,
            title="Data Explorer",
            icon="📂"
        ),

        st.Page(
            data_analysis_page,
            title="Data Analysis",
            icon="🧮"
        ),

        st.Page(
            visualizations_page,
            title="Visualizations",
            icon="📊"
        )
    ],

    "Analytics": [
        st.Page(
            advanced_analysis_page,
            title="Advanced Analysis",
            icon="📈"
        ),

        st.Page(
            eda_page,
            title="Exploratory Data Analysis",
            icon="🔍"
        )
    ],

    "Output": [
        st.Page(
            reports_page,
            title="Reports & Downloads",
            icon="📑"
        )
    ]
}


navigation = st.navigation(pages)

navigation.run()
