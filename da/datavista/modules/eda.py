"""
DATAVISTA - Exploratory Data Analysis Module

Provides functionality for generating dataset overviews, descriptive
statistics, categorical summaries, distribution analysis, and automated
exploratory data analysis insights.
"""

import pandas as pd


# ============================================================
# VALIDATION HELPERS
# ============================================================

def _validate_dataframe(df):
    """Validate that the input is a non-empty DataFrame."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if df.empty:
        raise ValueError("DataFrame cannot be empty.")


def _validate_series(series):
    """Validate that the input is a Pandas Series."""
    if not isinstance(series, pd.Series):
        raise TypeError("Input must be a Pandas Series.")


def _validate_column(df, column):
    """Validate that a column exists in the DataFrame."""
    if column not in df.columns:
        raise ValueError(
            f"Column '{column}' does not exist in the DataFrame."
        )


def _get_numeric_columns(df):
    """Return the names of numeric columns."""
    return df.select_dtypes(include="number").columns.tolist()


def _get_categorical_columns(df):
    """Return the names of categorical columns."""
    return df.select_dtypes(
        include=["object", "category", "bool", "str"]
    ).columns.tolist()


# ============================================================
# 1. EDA OVERVIEW
# ============================================================

def get_eda_overview(df):
    """Generate a high-level overview of a dataset."""
    _validate_dataframe(df)

    missing_values = df.isna().sum()

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "shape": df.shape,
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "numeric_columns": _get_numeric_columns(df),
        "categorical_columns": _get_categorical_columns(df),
        "missing_values": missing_values.astype(int).to_dict(),
        "total_missing_values": int(missing_values.sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage_bytes": int(
            df.memory_usage(deep=True).sum()
        )
    }


# ============================================================
# 2. DESCRIPTIVE STATISTICS
# ============================================================

def get_descriptive_statistics(df):
    """Generate descriptive statistics for numeric columns."""
    _validate_dataframe(df)

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        raise ValueError(
            "DataFrame must contain at least one numeric column."
        )

    return numeric_df.describe().T


# ============================================================
# 3. CATEGORICAL SUMMARY
# ============================================================

def get_categorical_summary(df):
    """Summarize categorical columns."""
    _validate_dataframe(df)

    categorical_df = df.select_dtypes(
        include=["object", "category", "bool"]
    )

    summary = []

    for column in categorical_df.columns:
        series = categorical_df[column]

        non_missing_count = int(series.count())
        unique_count = int(series.nunique(dropna=True))

        top_values = series.mode(dropna=True)

        top_value = (
            top_values.iloc[0]
            if not top_values.empty
            else None
        )

        top_frequency = (
            int(series.value_counts(dropna=True).iloc[0])
            if non_missing_count > 0
            else 0
        )

        summary.append({
            "column": column,
            "count": non_missing_count,
            "missing": int(series.isna().sum()),
            "unique": unique_count,
            "top": top_value,
            "frequency": top_frequency
        })

    return pd.DataFrame(
        summary,
        columns=[
            "column",
            "count",
            "missing",
            "unique",
            "top",
            "frequency"
        ]
    )


# ============================================================
# 4. VALUE COUNTS
# ============================================================

def get_value_counts(series):
    """Calculate category frequencies and percentages."""
    _validate_series(series)

    counts = series.value_counts(dropna=False)

    total = len(series)

    percentages = (
        counts / total * 100
        if total > 0
        else counts.astype(float)
    )

    return pd.DataFrame({
        "value": counts.index.tolist(),
        "count": counts.values,
        "percentage": percentages.values
    })


# ============================================================
# 5. DISTRIBUTION SUMMARY
# ============================================================

def get_distribution_summary(df):
    """Analyze the distributions of numeric columns."""
    _validate_dataframe(df)

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        raise ValueError(
            "DataFrame must contain at least one numeric column."
        )

    summary = []

    for column in numeric_df.columns:
        series = numeric_df[column].dropna()

        if series.empty:
            summary.append({
                "column": column,
                "mean": float("nan"),
                "median": float("nan"),
                "std": float("nan"),
                "min": float("nan"),
                "q1": float("nan"),
                "q3": float("nan"),
                "max": float("nan"),
                "iqr": float("nan"),
                "skewness": float("nan"),
                "kurtosis": float("nan")
            })
            continue

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)

        summary.append({
            "column": column,
            "mean": float(series.mean()),
            "median": float(series.median()),
            "std": float(series.std()),
            "min": float(series.min()),
            "q1": float(q1),
            "q3": float(q3),
            "max": float(series.max()),
            "iqr": float(q3 - q1),
            "skewness": float(series.skew()),
            "kurtosis": float(series.kurt())
        })

    return pd.DataFrame(summary)


# ============================================================
# 6. COLUMN RELATIONSHIPS
# ============================================================

def get_column_relationships(
    df,
    categorical_column,
    numeric_column
):
    """Explore a numeric variable across categorical groups."""
    _validate_dataframe(df)

    _validate_column(df, categorical_column)
    _validate_column(df, numeric_column)

    if categorical_column == numeric_column:
        raise ValueError(
            "Categorical and numeric columns must be different."
        )

    categorical_series = df[categorical_column]
    numeric_series = df[numeric_column]

    if not (
        pd.api.types.is_object_dtype(categorical_series)
        or pd.api.types.is_string_dtype(categorical_series)
        or isinstance(
            categorical_series.dtype,
            pd.CategoricalDtype
        )
        or pd.api.types.is_bool_dtype(categorical_series)
    ):
        raise TypeError(
            "Categorical column must contain categorical data."
        )

    if not pd.api.types.is_numeric_dtype(numeric_series):
        raise TypeError(
            "Numeric column must contain numeric data."
        )

    grouped = (
        df.groupby(
            categorical_column,
            dropna=False,
            observed=True
        )[numeric_column]
        .agg(["count", "mean", "median", "std"])
        .reset_index()
    )

    return grouped


# ============================================================
# 7. EDA INSIGHTS
# ============================================================

def get_eda_insights(df):
    """Generate rule-based observations about a dataset."""
    _validate_dataframe(df)

    insights = []

    total_cells = df.size
    total_missing = int(df.isna().sum().sum())

    # Missing values
    if total_missing > 0:
        missing_percentage = (
            total_missing / total_cells
        ) * 100

        insights.append(
            f"The dataset contains {total_missing} missing values "
            f"({missing_percentage:.2f}% of all cells)."
        )

        high_missing_columns = [
            column
            for column in df.columns
            if df[column].isna().mean() > 0.50
        ]

        for column in high_missing_columns:
            percentage = df[column].isna().mean() * 100

            insights.append(
                f"Column '{column}' has {percentage:.2f}% "
                "missing values."
            )

    else:
        insights.append(
            "The dataset contains no missing values."
        )

    # Duplicate rows
    duplicate_count = int(df.duplicated().sum())

    if duplicate_count > 0:
        insights.append(
            f"The dataset contains {duplicate_count} duplicate rows."
        )
    else:
        insights.append(
            "The dataset contains no duplicate rows."
        )

    # Constant columns
    constant_columns = [
        column
        for column in df.columns
        if df[column].nunique(dropna=False) == 1
    ]

    for column in constant_columns:
        insights.append(
            f"Column '{column}' contains only one unique value."
        )

    # Numeric distribution observations
    numeric_df = df.select_dtypes(include="number")

    for column in numeric_df.columns:
        series = numeric_df[column].dropna()

        if len(series) >= 3:
            skewness = series.skew()

            if pd.notna(skewness) and abs(skewness) > 1:
                direction = (
                    "positively"
                    if skewness > 0
                    else "negatively"
                )

                insights.append(
                    f"Column '{column}' is strongly "
                    f"{direction} skewed "
                    f"(skewness: {skewness:.2f})."
                )

    return insights


# ============================================================
# 8. COMPLETE EDA REPORT
# ============================================================

def generate_eda_report(df):
    """Generate a structured exploratory data analysis report."""
    _validate_dataframe(df)

    numeric_columns = _get_numeric_columns(df)
    categorical_columns = _get_categorical_columns(df)

    descriptive_statistics = (
        get_descriptive_statistics(df)
        if numeric_columns
        else pd.DataFrame()
    )

    distribution_summary = (
        get_distribution_summary(df)
        if numeric_columns
        else pd.DataFrame()
    )

    categorical_summary = get_categorical_summary(df)

    categorical_value_counts = {
        column: get_value_counts(df[column])
        for column in categorical_columns
    }

    return {
        "overview": get_eda_overview(df),
        "descriptive_statistics": descriptive_statistics,
        "categorical_summary": categorical_summary,
        "categorical_value_counts": categorical_value_counts,
        "distribution_summary": distribution_summary,
        "insights": get_eda_insights(df)
    }
