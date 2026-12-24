"""
DATAVISTA - Data Analysis Module

Provides functionality for calculating descriptive statistics,
measuring data dispersion, counting distinct values, and performing
group-by aggregations on datasets.
"""

import pandas as pd


# ============================================================
# INTERNAL VALIDATION HELPERS
# ============================================================

def _validate_series(series):
    """
    Validate that the input is a Pandas Series.
    """
    if not isinstance(series, pd.Series):
        raise TypeError("Input must be a Pandas Series.")


def _validate_numeric_series(series):
    """
    Validate that the input is a numeric Pandas Series.
    """
    _validate_series(series)

    if not pd.api.types.is_numeric_dtype(series):
        raise TypeError("Input Series must contain numeric data.")


# ============================================================
# 1. SUM
# ============================================================

def calculate_sum(series):
    """
    Calculate the sum of numeric values in a Series.

    Missing values are excluded.

    Parameters:
        series: Numeric Pandas Series.

    Returns:
        Numeric: Sum of the values.
    """
    _validate_numeric_series(series)

    return series.sum()


# ============================================================
# 2. MEAN / AVERAGE
# ============================================================

def calculate_mean(series):
    """
    Calculate the arithmetic mean of a numeric Series.

    Missing values are excluded.

    Parameters:
        series: Numeric Pandas Series.

    Returns:
        Numeric: Arithmetic mean.
    """
    _validate_numeric_series(series)

    return series.mean()


# ============================================================
# 3. MEDIAN
# ============================================================

def calculate_median(series):
    """
    Calculate the median of a numeric Series.

    Missing values are excluded.

    Parameters:
        series: Numeric Pandas Series.

    Returns:
        Numeric: Median value.
    """
    _validate_numeric_series(series)

    return series.median()


# ============================================================
# 4. MODE
# ============================================================

def calculate_mode(series):
    """
    Calculate the mode of a Series.

    Multiple modes are returned when multiple values
    occur with the same highest frequency.

    Parameters:
        series: Pandas Series.

    Returns:
        list: One or more mode values.
    """
    _validate_series(series)

    return series.mode(dropna=True).tolist()


# ============================================================
# 5. MINIMUM
# ============================================================

def calculate_min(series):
    """
    Find the minimum value in a Series.

    Missing values are excluded.

    Parameters:
        series: Pandas Series.

    Returns:
        Scalar: Minimum value.
    """
    _validate_series(series)

    return series.min()


# ============================================================
# 6. MAXIMUM
# ============================================================

def calculate_max(series):
    """
    Find the maximum value in a Series.

    Missing values are excluded.

    Parameters:
        series: Pandas Series.

    Returns:
        Scalar: Maximum value.
    """
    _validate_series(series)

    return series.max()


# ============================================================
# 7. COUNT
# ============================================================

def get_count(series):
    """
    Count the number of non-missing values in a Series.

    Parameters:
        series: Pandas Series.

    Returns:
        int: Number of non-missing values.
    """
    _validate_series(series)

    return int(series.count())


# ============================================================
# 8. DISTINCT COUNT
# ============================================================

def get_distinct_count(series, dropna=True):
    """
    Count the number of unique values in a Series.

    Parameters:
        series: Pandas Series.
        dropna: Whether to exclude missing values.

    Returns:
        int: Number of distinct values.
    """
    _validate_series(series)

    return int(series.nunique(dropna=dropna))


# ============================================================
# 9. VARIANCE
# ============================================================

def calculate_variance(series, ddof=1):
    """
    Calculate the variance of a numeric Series.

    Parameters:
        series: Numeric Pandas Series.
        ddof: Delta degrees of freedom.
              1 calculates sample variance.
              0 calculates population variance.

    Returns:
        Numeric: Variance.
    """
    _validate_numeric_series(series)

    if (
        not isinstance(ddof, int)
        or isinstance(ddof, bool)
        or ddof < 0
    ):
        raise ValueError("ddof must be a non-negative integer.")

    return series.var(ddof=ddof)


# ============================================================
# 10. STANDARD DEVIATION
# ============================================================

def calculate_standard_deviation(series, ddof=1):
    """
    Calculate the standard deviation of a numeric Series.

    Parameters:
        series: Numeric Pandas Series.
        ddof: Delta degrees of freedom.
              1 calculates sample standard deviation.
              0 calculates population standard deviation.

    Returns:
        Numeric: Standard deviation.
    """
    _validate_numeric_series(series)

    if (
        not isinstance(ddof, int)
        or isinstance(ddof, bool)
        or ddof < 0
    ):
        raise ValueError("ddof must be a non-negative integer.")

    return series.std(ddof=ddof)


# ============================================================
# 11. GROUP-BY AGGREGATION
# ============================================================

def group_by(df, group_column, value_column, aggregation="sum"):
    """
    Group a DataFrame by one column and aggregate another.

    Parameters:
        df: Input Pandas DataFrame.
        group_column: Column used to create groups.
        value_column: Column on which aggregation is performed.
        aggregation: Aggregation method.
                     Supported: sum, mean, median, count, min, max.

    Returns:
        pd.DataFrame: Grouped and aggregated results.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if group_column not in df.columns:
        raise ValueError(
            f"Group column '{group_column}' does not exist."
        )

    if value_column not in df.columns:
        raise ValueError(
            f"Value column '{value_column}' does not exist."
        )

    if group_column == value_column:
        raise ValueError(
            "Group column and value column must be different."
        )

    supported_aggregations = {
        "sum",
        "mean",
        "median",
        "count",
        "min",
        "max"
    }

    if aggregation not in supported_aggregations:
        raise ValueError(
            f"Unsupported aggregation. Choose from: "
            f"{', '.join(sorted(supported_aggregations))}."
        )

    if aggregation in {"sum", "mean", "median"}:
        if not pd.api.types.is_numeric_dtype(df[value_column]):
            raise TypeError(
                f"'{aggregation}' aggregation requires numeric data."
            )

    grouped_df = (
        df.groupby(
            group_column,
            dropna=False
        )[value_column]
        .agg(aggregation)
        .reset_index(name=f"{aggregation}_{value_column}")
    )

    return grouped_df
