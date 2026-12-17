import streamlit as st
import base64

# =============================================
# PAGE CONFIGURATION
# =============================================

st.set_page_config(
    page_title="DATAVISTA",
    page_icon="assets/datavista_favicon.png",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =============================================
# CUSTOM APPLICATION STYLING
# =============================================

def apply_custom_style():

    st.markdown(
        """
        <style>

        /* STREAMLIT HEADER AND TOOLBAR */

        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        [data-testid="stToolbar"] {
            visibility: visible !important;
        }

        /* APPLICATION BACKGROUND */

        .stApp {
            background:
                radial-gradient(
                    circle at top right,
                    #0B1733 0%,
                    transparent 45%
                ),
                linear-gradient(
                    135deg,
                    #050B1C,
                    #0B1733
                );

            color: #DCEBFF;
        }

        /* MAIN CONTENT AREA */

        .block-container {
            max-width: 1250px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        /* SIDEBAR */

        [data-testid="stSidebar"] {
            background: linear-gradient(
                180deg,
                #0B1733,
                #050B1C
            );

            border-right: 1px solid #168BFF;
        }

        [data-testid="stSidebar"] * {
            color: #DCEBFF;
        }

        /* HEADINGS */

        h1, h2, h3, h4 {
            color: #DCEBFF;
            font-weight: 600;
        }

        /* DIVIDERS */

        hr {
            border: none;
            height: 1px;

            background: linear-gradient(
                90deg,
                transparent,
                #00F0FF,
                #168BFF,
                #A855F7,
                transparent
            );
        }

        /* FEATURE CARDS */

        .feature-card {
            background: linear-gradient(
                145deg,
                #0B1733,
                #101D3D
            );

            border: 1px solid #168BFF;
            border-top: 3px solid #00F0FF;
            border-radius: 12px;

            padding: 22px;
            height: 220px;
            box-sizing: border-box;

            transition: all 0.3s ease;
        }

        .feature-card:hover {
            border-color: #00F0FF;
            box-shadow: 0 0 18px #00F0FF44;
            transform: translateY(-4px);
        }

        /* BUTTONS */

        .stButton > button {
            background: linear-gradient(
                90deg,
                #168BFF,
                #00F0FF
            );

            color: #050B1C;
            border: none;
            border-radius: 8px;
            font-weight: 600;

            transition: all 0.3s ease;
        }

        .stButton > button:hover {
            box-shadow: 0 0 15px #00F0FF88;
            border: none;
        }

        /* INPUT FIELDS */

        .stTextInput input,
        .stNumberInput input,
        .stSelectbox div,
        .stMultiSelect div {
            background-color: #0B1733;
            color: #DCEBFF;
            border-color: #168BFF;
        }

        /* DATAFRAMES */

        [data-testid="stDataFrame"] {
            border: 1px solid #168BFF;
            border-radius: 8px;
        }

        /* ALERTS AND INFO BOXES */

        [data-testid="stAlert"] {
            background-color: #0B1733;
            border: 1px solid #168BFF;
            border-radius: 8px;
        }

        /* DATAVISTA FOOTER */

        .datavista-footer {
            text-align: center;
            padding: 30px 15px 15px;
            margin-top: 65px;
            color: #8FA8CC;
        }

        .datavista-footer hr {
            border: none;
            height: 1px;

            background: linear-gradient(
                90deg,
                transparent,
                #00F0FF,
                #168BFF,
                #A855F7,
                transparent
            );

            margin-bottom: 30px;
        }

        .footer-title {
            color: #DCEBFF;
            font-size: 14px;
            font-weight: 700;
            letter-spacing: 1.5px;
            margin-bottom: 8px;
        }

        .footer-tagline {
            font-size: 13px;
            color: #8FA8CC;
            margin-bottom: 25px;
        }

        .footer-credit {
            font-size: 13px;
            color: #8FA8CC;
            margin-bottom: 8px;
        }

        .footer-copyright {
            font-size: 12px;
            color: #7186A8;
            margin-bottom: 25px;
        }

        .footer-description {
            font-size: 13px;
            color: #8FA8CC;
        }

        /* HIDE DEFAULT STREAMLIT FOOTER */

        footer {
            visibility: hidden;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


# =============================================
# DATAVISTA FOOTER
# =============================================

def render_footer():

    st.markdown(
        """
        <div class="datavista-footer">
        <hr>
        <div class="footer-title">DATAVISTA</div>
        <div class="footer-tagline">From Raw Data to Clear Insights.</div>
        <div class="footer-credit">Built by Aahish Aayan (Silver Bullet)</div>
        <div class="footer-copyright">© 2026 · DATAVISTA · All rights reserved</div>
        <div class="footer-description">Built with Python, curiosity, and a passion for data.</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =============================================
# PAGE 1: HOME
# =============================================

def home_page():

    # HERO SECTION

    st.markdown(
        """
        <style>
        /* Centre the image within its Streamlit column */
        div[data-testid="stHorizontalBlock"] 
        div[data-testid="column"]:nth-child(2) 
        div[data-testid="stImage"] {
            display: flex;
            justify-content: center;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    left, center, right = st.columns([1, 2, 1])

    with center:
        st.image(
            "assets/datavista_logo.png",
            width=400
        )

    st.divider()

    # WELCOME SECTION

    st.markdown("### Welcome to DATAVISTA")

    st.write(
        """
        Your workspace for exploring data, discovering patterns,
        and uncovering meaningful insights.
        """
    )

    # ABOUT SECTION

    st.markdown("### Explore Your Data. Discover Insights.")

    st.write(
        """
        DATAVISTA is a Data Analytics & Exploration Workbench
        designed to help you inspect datasets, perform statistical
        analysis, visualize patterns, and generate meaningful reports.
        """
    )

    st.divider()

    # FEATURES SECTION

    st.markdown("### What You Can Do with DATAVISTA")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="feature-card">
            <h4>📂 Data Exploration</h4>
            <p>Upload, inspect, and understand your datasets.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="feature-card">
            <h4>📊 Data Visualization</h4>
            <p>Discover patterns through interactive charts.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="feature-card">
            <h4>🔍 Automated EDA</h4>
            <p>Explore statistics and identify data quality issues.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    # WORKSPACE SECTION

    st.markdown("### Your Analytical Workspace")

    st.info(
        "Select a section from the sidebar to start exploring."
    )

    render_footer()


# =============================================
# PAGE 2: DATA EXPLORER
# =============================================

def data_explorer_page():

    st.title("📂 Data Explorer")

    st.write(
        "Upload, inspect, and understand your datasets."
    )

    st.info(
        "Data Explorer functionality will be integrated "
        "with the Data Ingestion module."
    )

    render_footer()


# =============================================
# PAGE 3: DATA ANALYSIS
# =============================================

def data_analysis_page():

    st.title("📊 Data Analysis")

    st.write(
        "Perform statistical calculations and analyze your data."
    )

    st.info(
        "Data Analysis functionality will be integrated "
        "with the Data Analysis module."
    )

    render_footer()


# =============================================
# PAGE 4: VISUALIZATIONS
# =============================================

def visualizations_page():

    st.title("📈 Data Visualizations")

    st.write(
        "Create interactive visualizations to understand "
        "patterns and trends in your data."
    )

    st.info(
        "Visualization functionality will be integrated "
        "with the Data Visualization module."
    )

    render_footer()


# =============================================
# PAGE 5: ADVANCED ANALYSIS
# =============================================

def advanced_analysis_page():

    st.title("🔬 Advanced Analysis")

    st.write(
        "Explore advanced statistical techniques "
        "and relationships within your dataset."
    )

    st.info(
        "Advanced Analysis functionality will be integrated "
        "with the Advanced Analysis module."
    )

    render_footer()


# =============================================
# PAGE 6: EXPLORATORY DATA ANALYSIS
# =============================================

def eda_page():

    st.title("🔍 Exploratory Data Analysis")

    st.write(
        "Automatically explore datasets and uncover "
        "important statistical insights."
    )

    st.info(
        "EDA functionality will be integrated "
        "with the Exploratory Data Analysis module."
    )

    render_footer()


# =============================================
# PAGE 7: REPORTS AND DOWNLOADS
# =============================================

def reports_page():

    st.title("📑 Reports & Downloads")

    st.write(
        "Generate analytical reports and export "
        "your datasets and results."
    )

    st.info(
        "Reporting functionality will be integrated "
        "with the Reporting module."
    )

    render_footer()


# =============================================
# APPLICATION NAVIGATION
# =============================================

pages = {

    "Workspace": [

        st.Page(
            home_page,
            title="Home",
            icon="🏠",
            default=True
        ),

        st.Page(
            data_explorer_page,
            title="Data Explorer",
            icon="📂"
        ),

    ],

    "Data Operations": [

        st.Page(
            data_analysis_page,
            title="Data Analysis",
            icon="📊"
        ),

    ],

    "Analytics": [

        st.Page(
            visualizations_page,
            title="Visualizations",
            icon="📈"
        ),

        st.Page(
            advanced_analysis_page,
            title="Advanced Analysis",
            icon="🔬"
        ),

        st.Page(
            eda_page,
            title="Exploratory Data Analysis",
            icon="🔍"
        ),

    ],

    "Output": [

        st.Page(
            reports_page,
            title="Reports & Downloads",
            icon="📑"
        ),

    ]

}


# =============================================
# RUN APPLICATION
# =============================================

apply_custom_style()

navigation = st.navigation(pages)

navigation.run()
