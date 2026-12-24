"""
DATAVISTA - Advanced Analysis Module

Provides functionality for percentile and quartile calculations,
outlier detection, distribution shape analysis, and correlation
analysis between numerical variables.
"""

import pandas as pd
from scipy.stats import (
    kurtosis,
    pearsonr,
    skew,
    spearmanr
)


# ============================================================
# INTERNAL VALIDATION HELPERS
# ============================================================

def _validate_series(series):
    """Validate that the input is a Pandas Series."""
    if not isinstance(series, pd.Series):
        raise TypeError("Input must be a Pandas Series.")

    if series.empty:
        raise ValueError("Series cannot be empty.")


def _validate_numeric_series(series):
    """Validate that the input Series contains numeric data."""
    _validate_series(series)

    if not pd.api.types.is_numeric_dtype(series):
        raise TypeError("Series must contain numeric data.")

    if series.dropna().empty:
        raise ValueError(
            "Series must contain at least one non-missing value."
        )


def _validate_dataframe(df):
    """Validate that the input is a non-empty DataFrame."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if df.empty:
        raise ValueError("DataFrame cannot be empty.")


# ============================================================
# 1. PERCENTILE
# ============================================================

def calculate_percentile(series, percentile):
    """Calculate a specified percentile of a numeric Series."""
    _validate_numeric_series(series)

    if (
        isinstance(percentile, bool)
        or not isinstance(percentile, (int, float))
        or not 0 <= percentile <= 100
    ):
        raise ValueError(
            "Percentile must be a number between 0 and 100."
        )

    return float(series.quantile(percentile / 100))


# ============================================================
# 2. QUARTILES
# ============================================================

def calculate_quartiles(series):
    """Calculate the first, second, and third quartiles."""
    _validate_numeric_series(series)

    quartiles = series.quantile([0.25, 0.50, 0.75])

    return {
        "Q1": float(quartiles.loc[0.25]),
        "Q2": float(quartiles.loc[0.50]),
        "Q3": float(quartiles.loc[0.75])
    }


# ============================================================
# 3. INTERQUARTILE RANGE (IQR)
# ============================================================

def calculate_iqr(series):
    """Calculate the interquartile range."""
    quartiles = calculate_quartiles(series)

    return quartiles["Q3"] - quartiles["Q1"]


# ============================================================
# 4. OUTLIER DETECTION
# ============================================================

def detect_outliers(series):
    """Detect outliers using the IQR method."""
    _validate_numeric_series(series)

    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    outliers = series[
        (series < lower_bound) | (series > upper_bound)
    ].dropna()

    return {
        "outliers": outliers,
        "lower_bound": float(lower_bound),
        "upper_bound": float(upper_bound),
        "outlier_count": int(len(outliers))
    }


# ============================================================
# 5. SKEWNESS
# ============================================================

def calculate_skewness(series):
    """Calculate the skewness of a numeric Series."""
    _validate_numeric_series(series)

    values = series.dropna()

    if len(values) < 3:
        raise ValueError(
            "At least three observations are required."
        )

    return float(skew(values, bias=False))


# ============================================================
# 6. KURTOSIS
# ============================================================

def calculate_kurtosis(series):
    """Calculate Fisher's excess kurtosis of a numeric Series."""
    _validate_numeric_series(series)

    values = series.dropna()

    if len(values) < 4:
        raise ValueError(
            "At least four observations are required."
        )

    return float(
        kurtosis(
            values,
            fisher=True,
            bias=False
        )
    )


# ============================================================
# 7. CORRELATION
# ============================================================

def calculate_correlation(series1, series2, method="pearson"):
    """Calculate Pearson or Spearman correlation between two Series."""
    _validate_numeric_series(series1)
    _validate_numeric_series(series2)

    if method not in ("pearson", "spearman"):
        raise ValueError(
            "Method must be either 'pearson' or 'spearman'."
        )

    if len(series1) != len(series2):
        raise ValueError(
            "Both Series must have the same length."
        )

    combined = pd.concat(
        [series1, series2],
        axis=1
    ).dropna()

    if len(combined) < 2:
        raise ValueError(
            "At least two paired non-missing observations are required."
        )

    if combined.iloc[:, 0].nunique() < 2:
        raise ValueError(
            "The first Series must contain varying values."
        )

    if combined.iloc[:, 1].nunique() < 2:
        raise ValueError(
            "The second Series must contain varying values."
        )

    if method == "pearson":
        correlation, _ = pearsonr(
            combined.iloc[:, 0],
            combined.iloc[:, 1]
        )
    else:
        correlation, _ = spearmanr(
            combined.iloc[:, 0],
            combined.iloc[:, 1]
        )

    return float(correlation)


# ============================================================
# 8. CORRELATION MATRIX
# ============================================================

def get_correlation_matrix(df):
    """Generate a correlation matrix for numeric DataFrame columns."""
    _validate_dataframe(df)

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        raise ValueError(
            "At least two numeric columns are required."
        )

    return numeric_df.corr()
