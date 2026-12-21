import streamlit as st
from io import BytesIO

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
