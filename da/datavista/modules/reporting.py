"""
DATAVISTA - Reporting Module

Provides consolidated EDA reports and dataset export functionality.
"""

import re
from io import BytesIO

import pandas as pd

from modules.eda import generate_eda_report


# ============================================================
# INTERNAL VALIDATION HELPERS
# ============================================================

def _validate_dataframe(df):
    """Validate that the input is a pandas DataFrame."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")


def _validate_sheet_name(sheet_name):
    """Validate an Excel worksheet name."""
    if not isinstance(sheet_name, str):
        raise TypeError("Sheet name must be a string.")

    if not sheet_name.strip():
        raise ValueError("Sheet name cannot be empty.")


# ============================================================
# INTERNAL EXCEL WORKSHEET HELPERS
# ============================================================

def _sanitize_sheet_name(sheet_name):
    """Remove characters that are invalid in Excel worksheet names."""
    sanitized = re.sub(r"[\[\]:*?/\\]", "_", str(sheet_name))
    sanitized = sanitized.strip().strip("'")

    if not sanitized:
        sanitized = "Report"

    return sanitized[:31]


def _get_unique_sheet_name(sheet_name, used_names):
    """Generate a unique Excel worksheet name."""
    base_name = _sanitize_sheet_name(sheet_name)
    candidate = base_name
    counter = 1

    while candidate.lower() in used_names:
        suffix = f"_{counter}"
        candidate = f"{base_name[:31 - len(suffix)]}{suffix}"
        counter += 1

    used_names.add(candidate.lower())

    return candidate


# ============================================================
# INTERNAL DATA CONVERSION HELPER
# ============================================================

def _convert_to_dataframe(data):
    """Convert different report data structures into DataFrames."""
    if isinstance(data, pd.DataFrame):
        return data

    if isinstance(data, pd.Series):
        return data.to_frame()

    if isinstance(data, dict):
        if not data:
            return pd.DataFrame(
                columns=["Metric", "Value"]
            )

        return pd.DataFrame(
            list(data.items()),
            columns=["Metric", "Value"]
        )

    if isinstance(data, list):
        if not data:
            return pd.DataFrame(
                columns=["Insight"]
            )

        if all(isinstance(item, dict) for item in data):
            return pd.DataFrame(data)

        return pd.DataFrame({
            "Insight": [str(item) for item in data]
        })

    return pd.DataFrame({
        "Value": [data]
    })


# ============================================================
# 1. CONSOLIDATED DATASET REPORT
# ============================================================

def generate_dataset_report(df):
    """
    Generate a consolidated EDA report for a dataset.

    Returns:
        dict: Structured EDA report.
    """
    _validate_dataframe(df)

    return generate_eda_report(df)


# ============================================================
# 2. CSV EXPORT
# ============================================================

def export_dataframe_to_csv(df):
    """
    Export a DataFrame as CSV bytes.

    Returns:
        bytes: CSV file content.
    """
    _validate_dataframe(df)

    return df.to_csv(index=False).encode("utf-8-sig")


# ============================================================
# 3. EXCEL DATASET EXPORT
# ============================================================

def export_dataframe_to_excel(df, sheet_name="Dataset"):
    """
    Export a DataFrame as an Excel workbook.

    Returns:
        bytes: Excel workbook content.
    """
    _validate_dataframe(df)
    _validate_sheet_name(sheet_name)

    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(
            writer,
            sheet_name=_sanitize_sheet_name(sheet_name),
            index=False
        )

    return output.getvalue()


# ============================================================
# 4. EDA REPORT EXCEL EXPORT
# ============================================================

def export_eda_report_to_excel(df):
    """
    Generate an EDA report and export it as a multi-sheet Excel workbook.

    Each report section is written to a separate worksheet.
    Categorical value counts are exported separately for each column.

    Returns:
        bytes: Excel workbook content.
    """
    _validate_dataframe(df)

    report = generate_dataset_report(df)
    output = BytesIO()
    used_names = set()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:

        for section_name, section_data in report.items():

            # Export categorical value counts separately.
            if (
                section_name == "categorical_value_counts"
                and isinstance(section_data, dict)
            ):
                for column_name, value_counts in section_data.items():
                    sheet_name = _get_unique_sheet_name(
                        f"{column_name}_counts",
                        used_names
                    )

                    result = _convert_to_dataframe(value_counts)

                    result.to_excel(
                        writer,
                        sheet_name=sheet_name,
                        index=False
                    )

                continue

            # Export all other report sections.
            sheet_name = _get_unique_sheet_name(
                section_name,
                used_names
            )

            result = _convert_to_dataframe(section_data)

            result.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False
            )

    return output.getvalue()
