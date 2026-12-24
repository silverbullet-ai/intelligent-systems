"""
DATAVISTA - Data Visualization Module

Provides functionality for creating interactive charts and visualising
patterns, distributions, and relationships within datasets.
"""

import pandas as pd
import plotly.express as px


# ============================================================
# 1. DATAFRAME VALIDATION
# ============================================================

def _validate_dataframe(df):
    """Validate that the input is a non-empty Pandas DataFrame."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if df.empty:
        raise ValueError("DataFrame cannot be empty.")


# ============================================================
# 2. COLUMN VALIDATION
# ============================================================

def _validate_columns(df, columns):
    """Validate that the requested columns exist in the DataFrame."""
    for column in columns:
        if column not in df.columns:
            raise ValueError(
                f"Column '{column}' does not exist in the DataFrame."
            )


# ============================================================
# 3. NUMERICAL COLUMN VALIDATION
# ============================================================

def _validate_numeric_columns(df, columns):
    """Validate that the requested columns contain numeric data."""
    for column in columns:
        if not pd.api.types.is_numeric_dtype(df[column]):
            raise TypeError(
                f"Column '{column}' must contain numeric data."
            )


# ============================================================
# 4. BAR CHART
# ============================================================

def create_bar_chart(df, x_column, y_column, title="Bar Chart"):
    """Create an interactive bar chart."""
    _validate_dataframe(df)
    _validate_columns(df, [x_column, y_column])
    _validate_numeric_columns(df, [y_column])

    return px.bar(
        df,
        x=x_column,
        y=y_column,
        title=title
    )


# ============================================================
# 5. LINE CHART
# ============================================================

def create_line_chart(df, x_column, y_column, title="Line Chart"):
    """Create an interactive line chart."""
    _validate_dataframe(df)
    _validate_columns(df, [x_column, y_column])
    _validate_numeric_columns(df, [y_column])

    return px.line(
        df,
        x=x_column,
        y=y_column,
        title=title
    )


# ============================================================
# 6. PIE CHART
# ============================================================

def create_pie_chart(
    df,
    names_column,
    values_column,
    title="Pie Chart"
):
    """Create an interactive pie chart."""
    _validate_dataframe(df)
    _validate_columns(df, [names_column, values_column])
    _validate_numeric_columns(df, [values_column])

    return px.pie(
        df,
        names=names_column,
        values=values_column,
        title=title
    )


# ============================================================
# 7. DONUT CHART
# ============================================================

def create_donut_chart(
    df,
    names_column,
    values_column,
    title="Donut Chart"
):
    """Create an interactive donut chart."""
    _validate_dataframe(df)
    _validate_columns(df, [names_column, values_column])
    _validate_numeric_columns(df, [values_column])

    return px.pie(
        df,
        names=names_column,
        values=values_column,
        title=title,
        hole=0.5
    )


# ============================================================
# 8. SCATTER PLOT
# ============================================================

def create_scatter_plot(
    df,
    x_column,
    y_column,
    title="Scatter Plot"
):
    """Create an interactive scatter plot."""
    _validate_dataframe(df)
    _validate_columns(df, [x_column, y_column])
    _validate_numeric_columns(df, [x_column, y_column])

    return px.scatter(
        df,
        x=x_column,
        y=y_column,
        title=title
    )


# ============================================================
# 9. HISTOGRAM
# ============================================================

def create_histogram(df, column, title="Histogram"):
    """Create an interactive histogram."""
    _validate_dataframe(df)
    _validate_columns(df, [column])
    _validate_numeric_columns(df, [column])

    return px.histogram(
        df,
        x=column,
        title=title
    )


# ============================================================
# 10. BOX PLOT
# ============================================================

def create_box_plot(df, column, title="Box Plot"):
    """Create an interactive box plot."""
    _validate_dataframe(df)
    _validate_columns(df, [column])
    _validate_numeric_columns(df, [column])

    return px.box(
        df,
        y=column,
        title=title
    )


# ============================================================
# 11. CORRELATION HEATMAP
# ============================================================

def create_correlation_heatmap(
    df,
    title="Correlation Heatmap"
):
    """Create a correlation heatmap for numerical columns."""
    _validate_dataframe(df)

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        raise ValueError(
            "DataFrame must contain at least one numeric column."
        )

    if numeric_df.shape[1] < 2:
        raise ValueError(
            "At least two numeric columns are required."
        )

    correlation_matrix = numeric_df.corr()

    return px.imshow(
        correlation_matrix,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title=title
    )
