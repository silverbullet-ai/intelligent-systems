import streamlit as st
from io import BytesIO
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from scipy.stats import gaussian_kde

from modules.ingestion import (
    load_csv,
    load_excel,
    get_dataset_preview,
    get_dataset_shape,
    get_column_info,
    get_missing_value_summary,
    get_duplicate_summary,
    get_data_quality_summary
)

from modules.analysis import (
    calculate_sum,
    calculate_mean,
    calculate_median,
    calculate_mode,
    calculate_min,
    calculate_max,
    get_count,
    get_distinct_count,
    calculate_variance,
    calculate_standard_deviation,
    group_by
)

from modules.visualization import (
    create_bar_chart,
    create_line_chart,
    create_pie_chart,
    create_donut_chart,
    create_scatter_plot,
    create_histogram,
    create_box_plot,
    create_correlation_heatmap
)

from modules.advanced_analysis import (
    calculate_percentile,
    calculate_quartiles,
    calculate_iqr,
    detect_outliers,
    calculate_skewness,
    calculate_kurtosis,
    calculate_correlation,
    get_correlation_matrix
)

from modules.eda import (
    get_eda_overview,
    get_descriptive_statistics,
    get_categorical_summary,
    get_value_counts,
    get_distribution_summary,
    get_column_relationships,
    get_eda_insights,
    generate_eda_report
)

from modules.reporting import (
    generate_dataset_report,
    export_dataframe_to_csv,
    export_dataframe_to_excel,
    export_eda_report_to_excel
)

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

    st.divider()

    # =========================================
    # DATASET UPLOAD
    # =========================================

    st.markdown("### Upload Your Dataset")

    uploaded_file = st.file_uploader(
        "Choose a CSV or Excel file",
        type=["csv", "xlsx"],
        help="Supported formats: CSV and Excel (.xlsx)"
    )

    if uploaded_file is not None:

        try:
            file_buffer = BytesIO(uploaded_file.getvalue())

            file_extension = uploaded_file.name.rsplit(".", 1)[-1].lower()

            if file_extension == "csv":
                df = load_csv(file_buffer)

            elif file_extension == "xlsx":
                df = load_excel(file_buffer)

            else:
                st.error("Unsupported file format.")
                return

            # Store dataset in session state

            st.session_state["dataset"] = df
            st.session_state["dataset_name"] = uploaded_file.name

            st.success(
                f"Successfully uploaded: {uploaded_file.name}"
            )

        except Exception as error:

            st.error(
                f"Unable to load dataset: {error}"
            )

            return

    # =========================================
    # CHECK DATASET AVAILABILITY
    # =========================================

    if "dataset" not in st.session_state:

        st.info(
            "Upload a dataset to begin exploring your data."
        )

        render_footer()
        return

    df = st.session_state["dataset"]
    dataset_name = st.session_state["dataset_name"]

    st.divider()

    # =========================================
    # DATASET OVERVIEW
    # =========================================

    st.markdown("### Dataset Overview")

    st.caption(f"Current Dataset: {dataset_name}")

    dataset_shape = get_dataset_shape(df)

    st.markdown("#### Dataset Dimensions")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="Total Rows",
            value=f"{dataset_shape['rows']:,}"
        )

    with col2:
        st.metric(
            label="Total Columns",
            value=f"{dataset_shape['columns']:,}"
        )


    # =========================================
    # DATASET PREVIEW
    # =========================================

    st.markdown("### Dataset Preview")

    preview = get_dataset_preview(df, rows=10)

    st.dataframe(
        preview,
        use_container_width=True
    )

    st.divider()

    # =========================================
    # DATASET ANALYSIS
    # =========================================

    st.markdown("### Dataset Analysis")

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Column Information",
            "Missing Values",
            "Duplicates",
            "Data Quality"
        ]
    )

    # COLUMN INFORMATION


    with tab1:
        st.markdown("#### Column Information")

        column_info = get_column_info(df)

        # Add total and missing value counts
        column_info["total_count"] = len(df)

        column_info["null_count"] = (
            column_info["total_count"]
            - column_info["non_null_count"]
        )

        # Arrange columns for better readability
        column_info = column_info[
            [
                "column_name",
                "data_type",
                "total_count",
                "non_null_count",
                "null_count"
            ]
        ]

        st.dataframe(
            column_info,
            use_container_width=True,
            hide_index=True
        )

    # MISSING VALUES


    with tab2:

        st.markdown("#### Missing Value Summary")

        missing_summary = get_missing_value_summary(df)

        # Calculate summary metrics
        total_missing = int(
            missing_summary["missing_count"].sum()
        )

        affected_columns = int(
            (missing_summary["missing_count"] > 0).sum()
        )

        total_cells = df.shape[0] * df.shape[1]

        missing_percentage = (
            (total_missing / total_cells) * 100
            if total_cells > 0 else 0
        )

        # Display metrics
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Missing Values",
                f"{total_missing:,}"
            )

        with col2:
            st.metric(
                "Affected Columns",
                f"{affected_columns:,}"
            )

        with col3:
            st.metric(
                "Missing Percentage",
                f"{missing_percentage:.2f}%"
            )

        st.divider()

        # Display missing-value details
        st.markdown("#### Column-wise Missing Values")

        columns_with_missing = missing_summary[
            missing_summary["missing_count"] > 0
        ]

        if columns_with_missing.empty:

            st.success("No missing values found in the dataset.")

        else:

            st.dataframe(
                columns_with_missing,
                use_container_width=True
            )


    # DUPLICATES

    with tab3:
        st.markdown("#### Duplicate Summary")

        duplicate_summary = get_duplicate_summary(df)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Rows",
                f"{duplicate_summary['total_rows']:,}"
            )

        with col2:
            st.metric(
                "Duplicate Records",
                f"{duplicate_summary['duplicate_count']:,}"
            )

        with col3:
            st.metric(
                "Duplicate Percentage",
                f"{duplicate_summary['duplicate_percentage']:.2f}%"
            )

        st.divider()

        if duplicate_summary["duplicate_count"] == 0:
            st.success("No duplicate records found in the dataset.")
        else:
            st.warning(
                f"{duplicate_summary['duplicate_count']:,} "
                "duplicate records detected in the dataset."
            )

    # DATA QUALITY


    with tab4:
        st.markdown("#### Data Quality Summary")

        quality_summary = get_data_quality_summary(df)

        # Dataset Dimensions
        st.markdown("##### Dataset Dimensions")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Rows",
                f"{quality_summary['total_rows']:,}"
            )

        with col2:
            st.metric(
                "Total Columns",
                f"{quality_summary['total_columns']:,}"
            )

        with col3:
            st.metric(
                "Total Cells",
                f"{quality_summary['total_cells']:,}"
            )

        st.divider()

        # Data Quality Indicators
        st.markdown("##### Data Quality Indicators")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Missing Values",
                f"{quality_summary['missing_values']:,}"
            )

        with col2:
            st.metric(
                "Duplicate Rows",
                f"{quality_summary['duplicate_rows']:,}"
            )

        with col3:
            st.metric(
                "Data Completeness",
                f"{quality_summary['completeness_percentage']:.2f}%"
            )

        st.divider()

        # Overall Data Quality Status
        if (
            quality_summary["missing_values"] == 0
            and quality_summary["duplicate_rows"] == 0
        ):
            st.success("Excellent! No missing values or duplicate rows detected.")
        elif quality_summary["completeness_percentage"] >= 90:
            st.warning("Good data completeness, but some quality issues were detected.")
        else:
            st.error("Low data completeness. The dataset requires further cleaning.")


    render_footer()


# =============================================
# PAGE 3: DATA ANALYSIS
# =============================================


def data_analysis_page():

    st.title("📊 Data Analysis")
    st.write("Perform statistical analysis on your dataset.")
    st.divider()

    # Check whether a dataset is available
    if "dataset" not in st.session_state:
        st.info("Please upload a dataset in Data Explorer first.")
        render_footer()
        return

    df = st.session_state["dataset"]

    st.markdown("### Basic Statistics")

    # Identify numerical columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numeric_columns:
        st.warning("No numerical columns found in the dataset.")
        render_footer()
        return

    selected_column = st.selectbox(
        "Select a numerical column",
        numeric_columns
    )

    series = df[selected_column]

    st.caption(f"Analyzing column: {selected_column}")

    st.divider()

    # Calculate statistics
    total_sum = calculate_sum(series)
    mean_value = calculate_mean(series)
    median_value = calculate_median(series)
    mode_values = calculate_mode(series)
    min_value = calculate_min(series)
    max_value = calculate_max(series)

    # Display statistical results
    st.markdown("#### Statistical Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Sum", f"{total_sum:,.2f}")

    with col2:
        st.metric("Mean", f"{mean_value:,.2f}")

    with col3:
        st.metric("Median", f"{median_value:,.2f}")

    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric("Minimum", f"{min_value:,.2f}")

    with col5:
        st.metric("Maximum", f"{max_value:,.2f}")

    with col6:
        st.metric(
            "Mode Count",
            f"{len(mode_values):,}"
        )


    st.divider()

    st.markdown("#### Mode Analysis")

    if mode_values:
        mode_display = "  |  ".join(
            f"{value:,.2f}" if isinstance(value, (int, float))
            else str(value)
            for value in mode_values
        )

        st.info(f"**Mode Values:** {mode_display}")

        if len(mode_values) == 1:
            st.caption(
                "The dataset has one mode (unimodal). "
                "This value occurs more frequently than any other value."
            )
        elif len(mode_values) == 2:
            st.caption(
                "The dataset has two modes (bimodal). "
                "Both values share the highest frequency."
            )
        else:
            st.caption(
                f"The dataset has {len(mode_values)} modes (multimodal). "
                "These values share the highest frequency."
            )
    else:
        st.info("No mode available for this column.")

    
    st.divider()

    # ============================================================
    # COUNT ANALYSIS
    # ============================================================

    st.markdown("### Count Analysis")

    st.write(
        "Explore the number of available and distinct values "
        "in a selected dataset column."
    )

    selected_count_column = st.selectbox(
        "Select a column for count analysis",
        df.columns.tolist(),
        key="count_analysis_column"
    )

    count_series = df[selected_count_column]

    # Calculate counts
    total_count = get_count(count_series)

    distinct_count = get_distinct_count(
        count_series,
        dropna=True
    )

    distinct_count_with_null = get_distinct_count(
        count_series,
        dropna=False
    )

    st.divider()

    # Display results
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Non-Missing Count",
            f"{total_count:,}"
        )

    with col2:
        st.metric(
            "Distinct Values",
            f"{distinct_count:,}"
        )

    with col3:
        st.metric(
            "Distinct Values (Including Null)",
            f"{distinct_count_with_null:,}"
        )

    st.divider()

    st.markdown("#### Understanding the Results")

    st.caption(
        "**Non-Missing Count:** Number of values excluding missing entries."
    )

    st.caption(
        "**Distinct Values:** Number of unique values excluding missing entries."
    )

    st.caption(
        "**Distinct Values (Including Null):** Number of unique values "
        "with missing values included as a distinct category."
    )


    st.divider()

    # ============================================================
    # DISPERSION ANALYSIS
    # ============================================================

    st.markdown("### Dispersion Analysis")

    st.write(
        "Measure how spread out the numerical values are "
        "from their mean."
    )

    dispersion_column = st.selectbox(
        "Select a numerical column for dispersion analysis",
        numeric_columns,
        key="dispersion_analysis_column"
    )

    dispersion_series = df[dispersion_column]

    # Calculate sample statistics
    sample_variance = calculate_variance(
        dispersion_series,
        ddof=1
    )

    sample_std = calculate_standard_deviation(
        dispersion_series,
        ddof=1
    )

    # Calculate population statistics
    population_variance = calculate_variance(
        dispersion_series,
        ddof=0
    )

    population_std = calculate_standard_deviation(
        dispersion_series,
        ddof=0
    )

    st.divider()

    # Variance
    st.markdown("#### Variance")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Sample Variance",
            f"{sample_variance:,.4f}"
        )

    with col2:
        st.metric(
            "Population Variance",
            f"{population_variance:,.4f}"
        )

    st.divider()

    # Standard Deviation
    st.markdown("#### Standard Deviation")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Sample Standard Deviation",
            f"{sample_std:,.4f}"
        )

    with col2:
        st.metric(
            "Population Standard Deviation",
            f"{population_std:,.4f}"
        )

    st.divider()

    # Explanation
    st.markdown("#### Understanding Dispersion")

    st.caption(
        "**Variance:** Measures the average squared deviation "
        "of values from their mean."
    )

    st.caption(
        "**Standard Deviation:** Measures the spread of values "
        "in the original unit of the data."
    )

    st.caption(
        "**Sample:** Uses n - 1 degrees of freedom."
    )

    st.caption(
        "**Population:** Uses n degrees of freedom."
    )


    st.divider()

    # ============================================================
    # GROUP BY ANALYSIS
    # ============================================================

    st.markdown("### Group By Analysis")

    st.write(
        "Group your dataset by a selected column and "
        "perform aggregations on another column."
    )

    # Column selection
    col1, col2 = st.columns(2)

    with col1:
        group_column = st.selectbox(
            "Select Grouping Column",
            df.columns.tolist(),
            key="group_by_column"
        )

    with col2:
        value_columns = [
            column for column in df.columns
            if column != group_column
        ]

        value_column = st.selectbox(
            "Select Value Column",
            value_columns,
            key="group_value_column"
        )

    # Aggregation selection
    aggregation = st.selectbox(
        "Select Aggregation Method",
        ["sum", "mean", "median", "count", "min", "max"],
        key="group_aggregation"
    )

    st.divider()

    # Perform grouping
    try:
        grouped_result = group_by(
            df=df,
            group_column=group_column,
            value_column=value_column,
            aggregation=aggregation
        )

        st.markdown("#### Grouped Results")

        st.dataframe(
            grouped_result,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Grouped by **{group_column}**, "
            f"aggregating **{value_column}** using "
            f"**{aggregation}**."
        )

    except (TypeError, ValueError) as error:
        st.error(f"Unable to perform grouping: {error}")


    render_footer()

# =============================================
# PAGE 4: VISUALIZATIONS
# =============================================


def visualizations_page():

    st.title("📈 Data Visualization")
    st.write("Transform your datasets into interactive visual insights.")
    st.divider()

    if "dataset" not in st.session_state:
        st.info("Please upload a dataset in Data Explorer first.")
        render_footer()
        return

    df = st.session_state["dataset"]

    st.markdown("### Comparison & Trends")

    chart_type = st.selectbox(
        "Select Visualization",
        ["Bar Chart", "Line Chart"],
        key="comparison_chart_type"
    )

    col1, col2 = st.columns(2)

    with col1:
        x_column = st.selectbox(
            "Select X-axis Column",
            df.columns.tolist(),
            key="comparison_x_column"
        )

    with col2:
        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        if not numeric_columns:
            st.warning("No numerical columns available for the Y-axis.")
            render_footer()
            return

        y_column = st.selectbox(
            "Select Y-axis Column",
            numeric_columns,
            key="comparison_y_column"
        )

    chart_title = st.text_input(
        "Chart Title",
        value=chart_type,
        key="comparison_chart_title"
    )

    st.divider()

    try:
        if chart_type == "Bar Chart":
            fig = create_bar_chart(
                df,
                x_column,
                y_column,
                title=chart_title
            )

        else:
            fig = create_line_chart(
                df,
                x_column,
                y_column,
                title=chart_title
            )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    except (TypeError, ValueError) as error:
        st.error(f"Unable to create visualization: {error}")


    st.divider()

    # ============================================================
    # COMPOSITION
    # ============================================================

    st.markdown("### Composition")

    st.write(
        "Visualize how numerical values are distributed "
        "across different categories."
    )

    composition_type = st.selectbox(
        "Select Visualization",
        ["Pie Chart", "Donut Chart"],
        key="composition_chart_type"
    )

    col1, col2 = st.columns(2)

    with col1:
        names_column = st.selectbox(
            "Select Category Column",
            df.columns.tolist(),
            key="composition_names_column"
        )

    with col2:
        composition_numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        if not composition_numeric_columns:
            st.warning("No numerical columns available for chart values.")
            render_footer()
            return

        values_column = st.selectbox(
            "Select Values Column",
            composition_numeric_columns,
            key="composition_values_column"
        )

    composition_title = st.text_input(
        "Chart Title",
        value=composition_type,
        key="composition_chart_title"
    )

    st.divider()

    try:
        if composition_type == "Pie Chart":
            fig = create_pie_chart(
                df,
                names_column,
                values_column,
                title=composition_title
            )

        else:
            fig = create_donut_chart(
                df,
                names_column,
                values_column,
                title=composition_title
            )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    except (TypeError, ValueError) as error:
        st.error(f"Unable to create visualization: {error}")

    st.divider()

    # ============================================================
    # DISTRIBUTION & RELATIONSHIPS
    # ============================================================

    st.markdown("### Distribution & Relationships")

    st.write(
        "Explore relationships between numerical variables "
        "and understand how values are distributed."
    )

    distribution_type = st.selectbox(
        "Select Visualization",
        ["Scatter Plot", "Histogram", "Box Plot"],
        key="distribution_chart_type"
    )

    distribution_numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not distribution_numeric_columns:
        st.warning("No numerical columns available for these visualizations.")
    else:

        if distribution_type == "Scatter Plot":

            if len(distribution_numeric_columns) < 2:
                st.warning(
                    "Scatter Plot requires at least two numerical columns."
                )
            else:
                col1, col2 = st.columns(2)

                with col1:
                    scatter_x = st.selectbox(
                        "Select X-axis Column",
                        distribution_numeric_columns,
                        key="scatter_x_column"
                    )

                with col2:
                    scatter_y_options = [
                        column for column in distribution_numeric_columns
                        if column != scatter_x
                    ]

                    scatter_y = st.selectbox(
                        "Select Y-axis Column",
                        scatter_y_options,
                        key="scatter_y_column"
                    )

                distribution_title = st.text_input(
                    "Chart Title",
                    value="Scatter Plot",
                    key="scatter_chart_title"
                )

                try:
                    fig = create_scatter_plot(
                        df,
                        scatter_x,
                        scatter_y,
                        title=distribution_title
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                except (TypeError, ValueError) as error:
                    st.error(f"Unable to create visualization: {error}")

        elif distribution_type == "Histogram":

            histogram_column = st.selectbox(
                "Select Numerical Column",
                distribution_numeric_columns,
                key="histogram_column"
            )

            distribution_title = st.text_input(
                "Chart Title",
                value="Histogram",
                key="histogram_chart_title"
            )

            try:
                fig = create_histogram(
                    df,
                    histogram_column,
                    title=distribution_title
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            except (TypeError, ValueError) as error:
                st.error(f"Unable to create visualization: {error}")

        else:

            box_column = st.selectbox(
                "Select Numerical Column",
                distribution_numeric_columns,
                key="box_plot_column"
            )

            distribution_title = st.text_input(
                "Chart Title",
                value="Box Plot",
                key="box_plot_chart_title"
            )

            try:
                fig = create_box_plot(
                    df,
                    box_column,
                    title=distribution_title
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            except (TypeError, ValueError) as error:
                st.error(f"Unable to create visualization: {error}")

    
    st.divider()

    # ============================================================
    # CORRELATION ANALYSIS
    # ============================================================

    st.markdown("### Correlation Analysis")

    st.write(
        "Explore relationships between numerical variables "
        "using a correlation heatmap."
    )

    st.markdown("#### Correlation Heatmap")

    st.caption(
        "The heatmap displays Pearson correlation coefficients "
        "between numerical columns."
    )

    try:
        fig = create_correlation_heatmap(
            df,
            title="Correlation Heatmap"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    except (TypeError, ValueError) as error:
        st.warning(
            f"Unable to generate correlation heatmap: {error}"
        )

    render_footer()


# =============================================
# PAGE 5: ADVANCED ANALYSIS
# =============================================



def advanced_analysis_page():

    st.title("🔬 Advanced Analysis")
    st.write(
        "Explore deeper statistical insights and "
        "relationships within your dataset."
    )
    st.divider()

    if "dataset" not in st.session_state:
        st.info("Please upload a dataset in Data Explorer first.")
        render_footer()
        return

    df = st.session_state["dataset"]

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numeric_columns:
        st.warning("No numerical columns found in the dataset.")
        render_footer()
        return

    # ============================================================
    # 1. PERCENTILE & QUARTILE ANALYSIS
    # ============================================================

    st.markdown("### Percentile & Quartile Analysis")

    selected_column = st.selectbox(
        "Select Numerical Column",
        numeric_columns,
        key="percentile_column"
    )

    series = df[selected_column]

    st.divider()

    # Custom Percentile
    st.markdown("#### Custom Percentile")

    percentile = st.slider(
        "Select Percentile",
        min_value=0,
        max_value=100,
        value=90,
        step=1,
        key="custom_percentile"
    )

    percentile_value = calculate_percentile(
        series,
        percentile
    )

    st.metric(
        f"{percentile}th Percentile",
        f"{percentile_value:,.2f}"
    )

    st.caption(
        f"{percentile}% of the observations are at or below "
        f"{percentile_value:,.2f}."
    )

    st.divider()

    # Quartiles
    st.markdown("#### Quartile Analysis")

    quartiles = calculate_quartiles(series)
    iqr_value = calculate_iqr(series)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Q1 (25th Percentile)", f"{quartiles['Q1']:,.2f}")

    with col2:
        st.metric("Q2 (50th Percentile)", f"{quartiles['Q2']:,.2f}")

    with col3:
        st.metric("Q3 (75th Percentile)", f"{quartiles['Q3']:,.2f}")

    with col4:
        st.metric("Interquartile Range", f"{iqr_value:,.2f}")

    st.caption(
        "IQR represents the spread of the middle 50% "
        "of the observations."
    )

    # ============================================================
    # 2. OUTLIER DETECTION
    # ============================================================

    st.divider()

    st.markdown("### Outlier Detection")

    st.write(
        "Identify potential outliers in numerical data "
        "using the Interquartile Range (IQR) method."
    )

    outlier_column = st.selectbox(
        "Select Numerical Column for Outlier Detection",
        numeric_columns,
        key="outlier_column"
    )

    outlier_series = df[outlier_column]

    st.divider()

    try:
        outlier_summary = detect_outliers(outlier_series)

        lower_bound = outlier_summary["lower_bound"]
        upper_bound = outlier_summary["upper_bound"]
        outlier_count = outlier_summary["outlier_count"]
        outlier_values = outlier_summary["outliers"]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Lower Bound",
                f"{lower_bound:,.2f}"
            )

        with col2:
            st.metric(
                "Upper Bound",
                f"{upper_bound:,.2f}"
            )

        with col3:
            st.metric(
                "Outlier Count",
                f"{outlier_count:,}"
            )

        st.divider()

        st.markdown("#### Detected Outlier Values")

        if outlier_count > 0:

            outlier_table = outlier_values.rename(
                "Outlier Value"
            ).to_frame()

            outlier_table.index.name = "Row Index"

            st.dataframe(
                outlier_table,
                use_container_width=True,
                hide_index=False
            )

            st.warning(
                f"{outlier_count:,} potential outlier(s) detected."
            )

        else:
            st.success("No potential outliers detected.")

    except (TypeError, ValueError) as error:
        st.error(f"Unable to perform outlier detection: {error}")

    
    # ============================================================
    # 3. DISTRIBUTION SHAPE ANALYSIS
    # ============================================================

    st.divider()

    st.markdown("### Distribution Shape Analysis")

    st.write(
        "Examine the shape of numerical distributions "
        "using skewness and kurtosis."
    )

    shape_column = st.selectbox(
        "Select Numerical Column for Distribution Analysis",
        numeric_columns,
        key="distribution_shape_column"
    )

    shape_series = df[shape_column]

    st.divider()

    try:
        skewness_value = calculate_skewness(shape_series)
        kurtosis_value = calculate_kurtosis(shape_series)

        clean_values = shape_series.dropna()

        # --------------------------------------------------------
        # SKEWNESS ANALYSIS
        # --------------------------------------------------------

        st.markdown("#### Skewness")

        st.metric(
            "Skewness Value",
            f"{skewness_value:,.4f}"
        )

        if skewness_value > 0.5:
            st.warning(
                "Positive Skewness: The distribution is right-skewed. "
                "It has a longer tail towards higher values."
            )

        elif skewness_value < -0.5:
            st.warning(
                "Negative Skewness: The distribution is left-skewed. "
                "It has a longer tail towards lower values."
            )

        else:
            st.success(
                "Approximately Symmetrical: The distribution has "
                "relatively balanced tails."
            )

        
        # Skewness Visualization
        st.markdown("##### Skewness Visualization")

        mean_value = clean_values.mean()
        median_value = clean_values.median()

        # Calculate KDE
        kde = gaussian_kde(clean_values)

        bandwidth = np.sqrt(kde.covariance[0, 0])

        x_values = np.linspace(
            clean_values.min() - 3 * bandwidth,
            clean_values.max() + 3 * bandwidth,
            300
        )

        kde_values = kde(x_values)

        skewness_fig = go.Figure()

        # Histogram
        skewness_fig.add_trace(
            go.Histogram(
                x=clean_values,
                histnorm="probability density",
                nbinsx=15,
                name="Observed Distribution",
                marker=dict(
                    color="#168BFF",
                    line=dict(color="#00F0FF", width=1)
                ),
                opacity=0.55
            )
        )

        # KDE Curve
        skewness_fig.add_trace(
            go.Scatter(
                x=x_values,
                y=kde_values,
                mode="lines",
                name="KDE Curve",
                line=dict(
                    color="#00F0FF",
                    width=3
                )
            )
        )

        # Mean Reference Line
        skewness_fig.add_vline(
            x=mean_value,
            line_dash="dash",
            line_color="#DCEBFF",
            line_width=2,
            annotation_text="Mean",
            annotation_position="top"
        )

        # Median Reference Line
        skewness_fig.add_vline(
            x=median_value,
            line_dash="dash",
            line_color="#A855F7",
            line_width=2,
            annotation_text="Median",
            annotation_position="bottom"
        )

        skewness_fig.update_layout(
            title=f"Skewness Distribution – {shape_column}",
            xaxis_title=shape_column,
            yaxis_title="Probability Density",
            template="plotly_dark",
            barmode="overlay",
            bargap=0.08,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )

        st.plotly_chart(
            skewness_fig,
            use_container_width=True
        )

        st.caption(
            "The KDE curve provides a smoothed view of the distribution. "
            "The mean and median reference lines help illustrate its asymmetry."
        )

        # --------------------------------------------------------
        # KURTOSIS ANALYSIS
        # --------------------------------------------------------

        st.divider()

        st.markdown("#### Kurtosis")

        st.metric(
            "Excess Kurtosis",
            f"{kurtosis_value:,.4f}"
        )

        if kurtosis_value > 0:
            st.warning(
                "Positive Excess Kurtosis (Leptokurtic): "
                "The distribution has heavier tails than a normal distribution."
            )

        elif kurtosis_value < 0:
            st.info(
                "Negative Excess Kurtosis (Platykurtic): "
                "The distribution has lighter tails than a normal distribution."
            )

        else:
            st.success(
                "Zero Excess Kurtosis (Mesokurtic): "
                "The distribution has the same excess kurtosis as a normal distribution."
            )

        # Kurtosis Visualization
        st.markdown("##### Kurtosis Visualization")

        std_value = clean_values.std(ddof=0)

        if std_value == 0:

            st.info(
                "A normal reference curve cannot be displayed "
                "because all valid observations have the same value."
            )

        else:

            x_values = np.linspace(
                mean_value - 4 * std_value,
                mean_value + 4 * std_value,
                300
            )

            normal_curve = (
                1 / (std_value * np.sqrt(2 * np.pi))
            ) * np.exp(
                -0.5 * ((x_values - mean_value) / std_value) ** 2
            )

            # Calculate KDE
            kde = gaussian_kde(clean_values)

            kde_values = kde(x_values)

            kurtosis_fig = go.Figure()

            # Observed Distribution
            kurtosis_fig.add_trace(
                go.Histogram(
                    x=clean_values,
                    histnorm="probability density",
                    nbinsx=15,
                    name="Observed Distribution",
                    marker=dict(color="#168BFF"),
                    opacity=0.45
                )
            )

            # KDE Curve
            kurtosis_fig.add_trace(
                go.Scatter(
                    x=x_values,
                    y=kde_values,
                    mode="lines",
                    name="KDE Curve",
                    line=dict(
                        color="#00F0FF",
                        width=3
                    )
                )
            )

            # Normal Reference Curve
            kurtosis_fig.add_trace(
                go.Scatter(
                    x=x_values,
                    y=normal_curve,
                    mode="lines",
                    name="Normal Reference",
                    line=dict(
                        color="#A855F7",
                        width=3,
                        dash="dot"
                    )
                )
            )

            kurtosis_fig.update_layout(
                title=f"Kurtosis Comparison – {shape_column}",
                xaxis_title=shape_column,
                yaxis_title="Probability Density",
                template="plotly_dark",
                barmode="overlay",
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="right",
                    x=1
                )
            )

            st.plotly_chart(
                kurtosis_fig,
                use_container_width=True
            )


        st.caption(
            "Compare the observed distribution with the normal reference "
            "curve to explore differences in distribution shape and tails."
        )

    except (TypeError, ValueError) as error:
        st.error(
            f"Unable to perform distribution shape analysis: {error}"
        )


    # ============================================================
    # 4. CORRELATION ANALYSIS
    # ============================================================

    st.divider()

    st.markdown("### Correlation Analysis")

    st.write(
        "Explore relationships between numerical variables "
        "using correlation coefficients and a correlation matrix."
    )

    # ------------------------------------------------------------
    # PAIRWISE CORRELATION
    # ------------------------------------------------------------

    st.markdown("#### Pairwise Correlation")

    col1, col2 = st.columns(2)

    with col1:
        correlation_column_1 = st.selectbox(
            "Select First Numerical Column",
            numeric_columns,
            key="correlation_column_1"
        )

    with col2:
        correlation_column_2 = st.selectbox(
            "Select Second Numerical Column",
            numeric_columns,
            index=1 if len(numeric_columns) > 1 else 0,
            key="correlation_column_2"
        )

    correlation_method = st.selectbox(
        "Select Correlation Method",
        ["Pearson", "Spearman"],
        key="correlation_method"
    )

    st.caption(
        "Pearson measures linear relationships, while Spearman "
        "measures monotonic relationships using ranks."
    )

    if correlation_column_1 == correlation_column_2:

        st.warning(
            "Please select two different numerical columns "
            "to calculate their correlation."
        )

    else:

        try:
            correlation_value = calculate_correlation(
                df[correlation_column_1],
                df[correlation_column_2],
                method=correlation_method.lower()
            )

            st.divider()

            st.markdown("##### Correlation Result")

            st.metric(
                f"{correlation_method} Correlation Coefficient",
                f"{correlation_value:.4f}"
            )

            # Correlation interpretation
            if abs(correlation_value) < 0.1:
                st.info(
                    "Very Weak or No Correlation: "
                    "There is little evidence of a relationship "
                    "between the selected variables."
                )

            elif abs(correlation_value) < 0.4:
                relationship = "Weak"

                if correlation_value > 0:
                    st.info(
                        f"{relationship} Positive Correlation: "
                        "The variables tend to move in the same direction."
                    )
                else:
                    st.info(
                        f"{relationship} Negative Correlation: "
                        "The variables tend to move in opposite directions."
                    )

            elif abs(correlation_value) < 0.7:
                relationship = "Moderate"

                if correlation_value > 0:
                    st.success(
                        f"{relationship} Positive Correlation: "
                        "The variables generally move in the same direction."
                    )
                else:
                    st.warning(
                        f"{relationship} Negative Correlation: "
                        "The variables generally move in opposite directions."
                    )

            else:
                relationship = "Strong"

                if correlation_value > 0:
                    st.success(
                        f"{relationship} Positive Correlation: "
                        "The variables have a strong tendency to move "
                        "in the same direction."
                    )
                else:
                    st.warning(
                        f"{relationship} Negative Correlation: "
                        "The variables have a strong tendency to move "
                        "in opposite directions."
                    )

            st.caption(
                "Correlation indicates association, not causation. "
                "The strength thresholds above are general guidelines."
            )

        except (TypeError, ValueError) as error:
            st.error(
                f"Unable to calculate correlation: {error}"
            )

    # ------------------------------------------------------------
    # CORRELATION MATRIX
    # ------------------------------------------------------------

    st.divider()

    st.markdown("#### Correlation Matrix")

    st.write(
        "Examine the correlation between all numerical columns "
        "using a correlation heatmap."
    )

    try:
        correlation_matrix = get_correlation_matrix(df)

        st.dataframe(
            correlation_matrix,
            use_container_width=True
        )

        st.markdown("##### Correlation Heatmap")

        heatmap_fig = go.Figure(
            data=go.Heatmap(
                z=correlation_matrix.values,
                x=correlation_matrix.columns.tolist(),
                y=correlation_matrix.index.tolist(),
                colorscale=[
                    [0.0, "#168BFF"],
                    [0.5, "#0B1733"],
                    [1.0, "#00F0FF"]
                ],
                zmin=-1,
                zmax=1,
                zmid=0,
                text=correlation_matrix.round(2).values,
                texttemplate="%{text}",
                colorbar=dict(
                    title="Correlation"
                ),
                hovertemplate=(
                    "Column X: %{x}<br>"
                    "Column Y: %{y}<br>"
                    "Correlation: %{z:.4f}"
                    "<extra></extra>"
                )
            )
        )

        heatmap_fig.update_layout(
            title="Correlation Matrix Heatmap",
            template="plotly_dark",
            xaxis_title="Numerical Columns",
            yaxis_title="Numerical Columns"
        )

        st.plotly_chart(
            heatmap_fig,
            use_container_width=True
        )

        st.caption(
            "Values closer to +1 indicate stronger positive correlation, "
            "values closer to -1 indicate stronger negative correlation, "
            "and values near 0 indicate weaker linear correlation."
        )

    except (TypeError, ValueError) as error:
        st.error(
            f"Unable to generate correlation matrix: {error}"
        )

    render_footer()


# =============================================
# PAGE 6: EXPLORATORY DATA ANALYSIS
# =============================================

def eda_page():

    st.title("Exploratory Data Analysis")

    st.write(
        "Explore your dataset and discover meaningful "
        "patterns, trends, and insights."
    )

    st.divider()

    if "dataset" not in st.session_state:
        st.info("Please upload a dataset in Data Explorer first.")
        render_footer()
        return

    df = st.session_state["dataset"]

    # ============================================================
    # 1. DATASET OVERVIEW
    # ============================================================

    st.markdown("### Dataset Overview")

    overview = get_eda_overview(df)

    # Dataset Dimensions
    st.markdown("#### Dataset Dimensions")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Rows",
            f"{overview['rows']:,}"
        )

    with col2:
        st.metric(
            "Total Columns",
            f"{overview['columns']:,}"
        )

    st.divider()

    # Column Categories
    st.markdown("#### Column Categories")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Numerical Columns",
            len(overview["numeric_columns"])
        )

    with col2:
        st.metric(
            "Categorical Columns",
            len(overview["categorical_columns"])
        )

    st.divider()

    # Data Quality Overview
    st.markdown("#### Data Quality Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Missing Values",
            f"{overview['total_missing_values']:,}"
        )

    with col2:
        st.metric(
            "Duplicate Rows",
            f"{overview['duplicate_rows']:,}"
        )

    with col3:
        memory_mb = overview["memory_usage_bytes"] / (1024 ** 2)

        st.metric(
            "Memory Usage",
            f"{memory_mb:.2f} MB"
        )

    st.divider()

    # Column Information
    st.markdown("#### Column Information")

    column_information = pd.DataFrame({
        "Column Name": overview["column_names"],
        "Data Type": [
            overview["data_types"][column]
            for column in overview["column_names"]
        ],
        "Missing Values": [
            overview["missing_values"][column]
            for column in overview["column_names"]
        ]
    })

    st.dataframe(
        column_information,
        use_container_width=True,
        hide_index=True
    )


    # ============================================================
    # 2. DESCRIPTIVE STATISTICS
    # ============================================================

    st.divider()

    st.markdown("### Descriptive Statistics")

    st.write(
        "Get a statistical summary of all numerical columns "
        "in your dataset."
    )

    try:
        descriptive_stats = get_descriptive_statistics(df)

        st.dataframe(
            descriptive_stats,
            use_container_width=True
        )

        st.caption(
            "Statistical summary includes count, mean, standard "
            "deviation, minimum, quartiles, and maximum values."
        )

    except ValueError as error:
        st.info(str(error))


    # ============================================================
    # 3. CATEGORICAL ANALYSIS
    # ============================================================

    st.divider()

    st.markdown("### Categorical Analysis")

    st.write(
        "Explore categorical columns, their unique values, "
        "frequencies, and percentage distributions."
    )

    categorical_summary = get_categorical_summary(df)

    if categorical_summary.empty:

        st.info(
            "No categorical columns found in the dataset."
        )

    else:

        # Categorical Summary
        st.markdown("#### Categorical Summary")

        st.dataframe(
            categorical_summary,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Value Counts
        st.markdown("#### Category Frequency Analysis")

        categorical_columns = categorical_summary["column"].tolist()

        selected_categorical_column = st.selectbox(
            "Select Categorical Column",
            categorical_columns,
            key="eda_categorical_column"
        )

        value_counts = get_value_counts(
            df[selected_categorical_column]
        )

        st.dataframe(
            value_counts,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Frequency represents the number of occurrences "
            "of each category. Percentage represents its "
            "share of the total observations."
        )
    

    # ============================================================
    # 4. DISTRIBUTION SUMMARY
    # ============================================================

    st.divider()

    st.markdown("### Distribution Summary")

    st.write(
        "Explore the statistical distribution of numerical "
        "columns using measures of central tendency, dispersion, "
        "and distribution shape."
    )

    try:
        distribution_summary = get_distribution_summary(df)

        st.dataframe(
            distribution_summary,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "The summary includes mean, median, standard deviation, "
            "minimum, quartiles, maximum, IQR, skewness, and kurtosis."
        )

    except ValueError as error:
        st.info(str(error))

    # ============================================================
    # 5. COLUMN RELATIONSHIPS
    # ============================================================

    st.divider()

    st.markdown("### Column Relationships")

    st.write(
        "Explore how numerical values vary across different "
        "categorical groups in your dataset."
    )

    # Identify categorical and numerical columns
    categorical_columns = df.select_dtypes(
        include=["object", "category", "bool", "str"]
    ).columns.tolist()

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not categorical_columns:
        st.info(
            "No categorical columns found in the dataset."
        )

    elif not numeric_columns:
        st.info(
            "No numerical columns found in the dataset."
        )

    else:

        col1, col2 = st.columns(2)

        with col1:
            selected_categorical_column = st.selectbox(
                "Select Categorical Column",
                categorical_columns,
                key="eda_relationship_categorical"
            )

        with col2:
            selected_numeric_column = st.selectbox(
                "Select Numerical Column",
                numeric_columns,
                key="eda_relationship_numeric"
            )

        try:
            relationship_summary = get_column_relationships(
                df,
                selected_categorical_column,
                selected_numeric_column
            )

            st.divider()

            st.markdown("#### Relationship Summary")

            st.dataframe(
                relationship_summary,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Compare count, mean, median, and standard deviation "
                "of the selected numerical column across categories."
            )

        except (TypeError, ValueError) as error:
            st.error(
                f"Unable to analyse column relationships: {error}"
            )
        
    # ============================================================
    # 6. AUTOMATED EDA INSIGHTS
    # ============================================================

    st.divider()

    st.markdown("### Automated EDA Insights")

    st.write(
        "Automatically discover notable observations about "
        "your dataset, including missing values, duplicate rows, "
        "constant columns, and numerical distribution patterns."
    )

    try:
        insights = get_eda_insights(df)

        if insights:

            st.markdown("#### Generated Insights")

            for index, insight in enumerate(insights, start=1):

                st.info(
                    f"**Insight {index}:** {insight}"
                )

        else:
            st.success(
                "No notable observations were identified in the dataset."
            )

    except (TypeError, ValueError) as error:
        st.error(
            f"Unable to generate EDA insights: {error}"
        )


    render_footer()



# =============================================
# PAGE 7: REPORTS AND DOWNLOADS
# =============================================

def reports_page():

    st.title("Reports & Exports")

    st.write(
        "Generate analytical reports and export your datasets "
        "in convenient formats."
    )

    st.divider()

    if "dataset" not in st.session_state:
        st.info("Please upload a dataset in Data Explorer first.")
        render_footer()
        return

    df = st.session_state["dataset"]

    dataset_name = st.session_state.get(
        "dataset_name",
        "dataset"
    )

    # ============================================================
    # 1. DATASET EXPORT
    # ============================================================

    st.markdown("### Dataset Export")

    st.write(
        "Download your original dataset in CSV or Excel format."
    )

    # CSV Export
    st.markdown("#### CSV Export")

    try:
        csv_data = export_dataframe_to_csv(df)

        csv_filename = f"{dataset_name.rsplit('.', 1)[0]}.csv"

        st.download_button(
            label="Download CSV",
            data=csv_data,
            file_name=csv_filename,
            mime="text/csv",
            use_container_width=True
        )

    except (TypeError, ValueError) as error:
        st.error(f"Unable to export CSV: {error}")

    st.divider()

    # Excel Export
    st.markdown("#### Excel Export")

    sheet_name = st.text_input(
        "Excel Worksheet Name",
        value="Dataset",
        max_chars=31,
        key="dataset_export_sheet_name"
    )

    try:
        excel_data = export_dataframe_to_excel(
            df,
            sheet_name=sheet_name
        )

        excel_filename = f"{dataset_name.rsplit('.', 1)[0]}.xlsx"

        st.download_button(
            label="Download Excel",
            data=excel_data,
            file_name=excel_filename,
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            ),
            use_container_width=True
        )

    except (TypeError, ValueError) as error:
        st.error(f"Unable to export Excel: {error}")

    
    # ============================================================
    # 2. EDA REPORT PREVIEW
    # ============================================================

    st.divider()

    st.markdown("### EDA Report Preview")

    st.write(
        "Review a consolidated overview of your dataset, "
        "statistical analysis, categorical distributions, "
        "and automatically generated insights."
    )

    try:
        eda_report = generate_dataset_report(df)

        # --------------------------------------------------------
        # DATASET OVERVIEW
        # --------------------------------------------------------

        st.markdown("#### Dataset Overview")

        overview = eda_report["overview"]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Rows",
                f"{overview['rows']:,}"
            )

        with col2:
            st.metric(
                "Total Columns",
                f"{overview['columns']:,}"
            )

        with col3:
            st.metric(
                "Missing Values",
                f"{overview['total_missing_values']:,}"
            )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Duplicate Rows",
                f"{overview['duplicate_rows']:,}"
            )

        with col2:
            st.metric(
                "Numerical Columns",
                len(overview["numeric_columns"])
            )

        with col3:
            st.metric(
                "Categorical Columns",
                len(overview["categorical_columns"])
            )

        # --------------------------------------------------------
        # DESCRIPTIVE STATISTICS
        # --------------------------------------------------------

        st.divider()

        st.markdown("#### Descriptive Statistics")

        descriptive_stats = eda_report["descriptive_statistics"]

        if descriptive_stats.empty:
            st.info("No descriptive statistics available.")
        else:
            st.dataframe(
                descriptive_stats,
                use_container_width=True
            )

        # --------------------------------------------------------
        # CATEGORICAL SUMMARY
        # --------------------------------------------------------

        st.divider()

        st.markdown("#### Categorical Summary")

        categorical_summary = eda_report["categorical_summary"]

        if categorical_summary.empty:
            st.info("No categorical summary available.")
        else:
            st.dataframe(
                categorical_summary,
                use_container_width=True,
                hide_index=True
            )

        # --------------------------------------------------------
        # CATEGORICAL VALUE COUNTS
        # --------------------------------------------------------

        st.divider()

        st.markdown("#### Categorical Value Counts")

        categorical_value_counts = eda_report[
            "categorical_value_counts"
        ]

        if not categorical_value_counts:
            st.info("No categorical value counts available.")

        else:
            for column_name, value_counts in categorical_value_counts.items():

                with st.expander(f"{column_name} – Value Counts"):

                    st.dataframe(
                        value_counts,
                        use_container_width=True,
                        hide_index=True
                    )

        # --------------------------------------------------------
        # DISTRIBUTION SUMMARY
        # --------------------------------------------------------

        st.divider()

        st.markdown("#### Distribution Summary")

        distribution_summary = eda_report["distribution_summary"]

        if distribution_summary.empty:
            st.info("No distribution summary available.")
        else:
            st.dataframe(
                distribution_summary,
                use_container_width=True,
                hide_index=True
            )

        # --------------------------------------------------------
        # AUTOMATED EDA INSIGHTS
        # --------------------------------------------------------

        st.divider()

        st.markdown("#### Automated EDA Insights")

        insights = eda_report["insights"]

        if insights:

            for index, insight in enumerate(insights, start=1):

                st.info(
                    f"**Insight {index}:** {insight}"
                )

        else:
            st.success(
                "No notable observations were identified."
            )

    except (TypeError, ValueError, KeyError) as error:

        st.error(
            f"Unable to generate EDA report preview: {error}"
        )

    
    # ============================================================
    # 3. EDA REPORT EXPORT
    # ============================================================

    st.divider()

    st.markdown("### EDA Report Export")

    st.write(
        "Download a complete Exploratory Data Analysis report "
        "as a multi-sheet Excel workbook."
    )

    st.markdown("#### Excel Report")

    st.info(
        "The workbook includes separate worksheets for dataset "
        "overview, descriptive statistics, categorical summary, "
        "value counts, distribution summary, and automated insights."
    )

    try:
        eda_excel_data = export_eda_report_to_excel(df)

        report_filename = (
            f"{dataset_name.rsplit('.', 1)[0]}_EDA_Report.xlsx"
        )

        st.download_button(
            label="Download EDA Report",
            data=eda_excel_data,
            file_name=report_filename,
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            ),
            use_container_width=True
        )

    except (TypeError, ValueError, KeyError) as error:

        st.error(
            f"Unable to export EDA report: {error}"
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
