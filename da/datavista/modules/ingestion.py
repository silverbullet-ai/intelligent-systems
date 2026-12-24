"""
DATAVISTA - Data Ingestion Module

Provides functionality for loading datasets, inspecting their structure,
and evaluating basic data quality.
"""

import pandas as pd


# ============================================================
# 1. CSV FILE LOADING
# ============================================================

def load_csv(file):
    """
    Load a CSV file into a Pandas DataFrame.

    Parameters:
        file: CSV file path or file-like object.

    Returns:
        pd.DataFrame: Loaded dataset.
    """
    return pd.read_csv(file)


# ============================================================
# 2. EXCEL FILE LOADING
# ============================================================

def load_excel(file, sheet_name=0):
    """
    Load an Excel worksheet into a Pandas DataFrame.

    Parameters:
        file: Excel file path or file-like object.
        sheet_name: Worksheet name or index.
                    Defaults to the first worksheet.

    Returns:
        pd.DataFrame: Loaded dataset.
    """
    return pd.read_excel(
        file,
        sheet_name=sheet_name,
        engine="openpyxl"
    )


# ============================================================
# 3. DATASET PREVIEW
# ============================================================

def get_dataset_preview(df, rows=5):
    """
    Return the first few rows of a dataset.

    Parameters:
        df: Input Pandas DataFrame.
        rows: Number of rows to display.

    Returns:
        pd.DataFrame: Dataset preview.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if rows < 0:
        raise ValueError("Number of rows cannot be negative.")

    return df.head(rows)


# ============================================================
# 4. DATASET DIMENSIONS
# ============================================================

def get_dataset_shape(df):
    """
    Return the dimensions of a dataset.

    Parameters:
        df: Input Pandas DataFrame.

    Returns:
        dict: Number of rows and columns.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    rows, columns = df.shape

    return {
        "rows": rows,
        "columns": columns
    }


# ============================================================
# 5. COLUMN NAMES AND DATA TYPES
# ============================================================

def get_column_info(df):
    """
    Return information about each dataset column.

    Parameters:
        df: Input Pandas DataFrame.

    Returns:
        pd.DataFrame: Column names, data types and
                      non-null value counts.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    column_info = pd.DataFrame({
        "column_name": df.columns,
        "data_type": df.dtypes.astype(str).values,
        "non_null_count": df.count().values
    })

    return column_info


# ============================================================
# 6. MISSING-VALUE ANALYSIS
# ============================================================

def get_missing_value_summary(df):
    """
    Calculate missing-value statistics for each column.

    Parameters:
        df: Input Pandas DataFrame.

    Returns:
        pd.DataFrame: Missing count and percentage
                      for each column.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    missing_count = df.isnull().sum()
    total_rows = len(df)

    if total_rows == 0:
        missing_percentage = pd.Series(
            0.0,
            index=df.columns
        )
    else:
        missing_percentage = (
            missing_count / total_rows
        ) * 100

    summary = pd.DataFrame({
        "missing_count": missing_count,
        "missing_percentage": missing_percentage.round(2)
    })

    return summary


# ============================================================
# 7. DUPLICATE-RECORD DETECTION
# ============================================================

def get_duplicate_summary(df):
    """
    Identify duplicate records in a dataset.

    Parameters:
        df: Input Pandas DataFrame.

    Returns:
        dict: Total rows, duplicate count and
              duplicate percentage.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    total_rows = len(df)
    duplicate_count = int(df.duplicated().sum())

    if total_rows == 0:
        duplicate_percentage = 0.0
    else:
        duplicate_percentage = (
            duplicate_count / total_rows
        ) * 100

    return {
        "total_rows": total_rows,
        "duplicate_count": duplicate_count,
        "duplicate_percentage": round(
            duplicate_percentage,
            2
        )
    }


# ============================================================
# 8. DATA QUALITY SUMMARY
# ============================================================

def get_data_quality_summary(df):
    """
    Generate an overall data quality summary.

    Parameters:
        df: Input Pandas DataFrame.

    Returns:
        dict: Dataset dimensions, missing values,
              duplicate records and completeness.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    total_rows, total_columns = df.shape
    total_cells = total_rows * total_columns

    missing_count = int(df.isnull().sum().sum())
    duplicate_count = int(df.duplicated().sum())

    if total_cells == 0:
        completeness_percentage = 100.0
    else:
        completeness_percentage = (
            (total_cells - missing_count) / total_cells
        ) * 100

    return {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "total_cells": total_cells,
        "missing_values": missing_count,
        "duplicate_rows": duplicate_count,
        "completeness_percentage": round(
            completeness_percentage,
            2
        )
    }
