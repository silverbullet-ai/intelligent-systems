"""
Tests for DATAVISTA Reporting Module.
"""

from io import BytesIO

import pandas as pd
import pytest
from openpyxl import load_workbook

from modules.reporting import (
    generate_dataset_report,
    export_dataframe_to_csv,
    export_dataframe_to_excel,
    export_eda_report_to_excel,
)


# --------------------------------------------------
# Fixtures
# --------------------------------------------------

@pytest.fixture
def sample_dataframe():
    """Create a sample DataFrame for reporting tests."""

    return pd.DataFrame({
        "category": ["A", "B", "A", "C", "B", "A"],
        "sales": [100, 200, 150, 300, 250, 175],
        "profit": [20, 40, 30, 60, 50, 35],
        "quantity": [2, 4, 3, 6, 5, 3],
    })


@pytest.fixture
def sample_dataframe_with_missing_values():
    """Create a DataFrame containing missing values."""

    return pd.DataFrame({
        "category": ["A", "B", None, "A"],
        "sales": [100, 200, None, 150],
        "profit": [20, 40, 30, None],
    })


# --------------------------------------------------
# generate_dataset_report()
# --------------------------------------------------

def test_generate_dataset_report_returns_dictionary(sample_dataframe):
    result = generate_dataset_report(sample_dataframe)

    assert isinstance(result, dict)


def test_generate_dataset_report_contains_expected_sections(sample_dataframe):
    result = generate_dataset_report(sample_dataframe)

    expected_sections = {
        "overview",
        "descriptive_statistics",
        "categorical_summary",
        "categorical_value_counts",
        "distribution_summary",
        "insights",
    }

    assert set(result.keys()) == expected_sections


def test_generate_dataset_report_contains_dataset_overview(sample_dataframe):
    result = generate_dataset_report(sample_dataframe)

    assert isinstance(result["overview"], dict)
    assert not result["overview"].empty if isinstance(
        result["overview"], pd.DataFrame
    ) else bool(result["overview"])


def test_generate_dataset_report_handles_missing_values(
    sample_dataframe_with_missing_values,
):
    result = generate_dataset_report(
        sample_dataframe_with_missing_values
    )

    assert isinstance(result, dict)
    assert "insights" in result


def test_generate_dataset_report_rejects_non_dataframe():
    with pytest.raises(TypeError):
        generate_dataset_report([1, 2, 3])


# --------------------------------------------------
# export_dataframe_to_csv()
# --------------------------------------------------

def test_export_dataframe_to_csv_returns_bytes(sample_dataframe):
    result = export_dataframe_to_csv(sample_dataframe)

    assert isinstance(result, bytes)


def test_export_dataframe_to_csv_contains_correct_data(sample_dataframe):
    result = export_dataframe_to_csv(sample_dataframe)

    exported_df = pd.read_csv(BytesIO(result))

    pd.testing.assert_frame_equal(
        exported_df,
        sample_dataframe,
    )


def test_export_dataframe_to_csv_excludes_index(sample_dataframe):
    result = export_dataframe_to_csv(sample_dataframe)

    exported_df = pd.read_csv(BytesIO(result))

    assert "Unnamed: 0" not in exported_df.columns


def test_export_dataframe_to_csv_preserves_column_names(sample_dataframe):
    result = export_dataframe_to_csv(sample_dataframe)

    exported_df = pd.read_csv(BytesIO(result))

    assert exported_df.columns.tolist() == sample_dataframe.columns.tolist()


def test_export_dataframe_to_csv_handles_empty_dataframe():
    df = pd.DataFrame()

    result = export_dataframe_to_csv(df)

    assert isinstance(result, bytes)
    assert result.decode("utf-8-sig").strip() == ""


def test_export_dataframe_to_csv_rejects_non_dataframe():
    with pytest.raises(TypeError):
        export_dataframe_to_csv([1, 2, 3])


# --------------------------------------------------
# export_dataframe_to_excel()
# --------------------------------------------------

def test_export_dataframe_to_excel_returns_bytes(sample_dataframe):
    result = export_dataframe_to_excel(sample_dataframe)

    assert isinstance(result, bytes)


def test_export_dataframe_to_excel_contains_correct_data(sample_dataframe):
    result = export_dataframe_to_excel(sample_dataframe)

    exported_df = pd.read_excel(BytesIO(result))

    pd.testing.assert_frame_equal(
        exported_df,
        sample_dataframe,
    )


def test_export_dataframe_to_excel_uses_default_sheet_name(
    sample_dataframe,
):
    result = export_dataframe_to_excel(sample_dataframe)

    workbook = load_workbook(BytesIO(result))

    assert workbook.sheetnames == ["Dataset"]


def test_export_dataframe_to_excel_accepts_custom_sheet_name(
    sample_dataframe,
):
    result = export_dataframe_to_excel(
        sample_dataframe,
        sheet_name="Sales Report",
    )

    workbook = load_workbook(BytesIO(result))

    assert "Sales Report" in workbook.sheetnames


def test_export_dataframe_to_excel_sanitizes_invalid_sheet_name(
    sample_dataframe,
):
    result = export_dataframe_to_excel(
        sample_dataframe,
        sheet_name="Sales/Report:2026",
    )

    workbook = load_workbook(BytesIO(result))

    assert workbook.sheetnames == ["Sales_Report_2026"]


def test_export_dataframe_to_excel_limits_sheet_name_length(
    sample_dataframe,
):
    long_name = "A" * 50

    result = export_dataframe_to_excel(
        sample_dataframe,
        sheet_name=long_name,
    )

    workbook = load_workbook(BytesIO(result))

    assert len(workbook.sheetnames[0]) <= 31


def test_export_dataframe_to_excel_rejects_invalid_sheet_name(
    sample_dataframe,
):
    with pytest.raises(ValueError):
        export_dataframe_to_excel(
            sample_dataframe,
            sheet_name="   ",
        )


def test_export_dataframe_to_excel_rejects_non_string_sheet_name(
    sample_dataframe,
):
    with pytest.raises(TypeError):
        export_dataframe_to_excel(
            sample_dataframe,
            sheet_name=123,
        )


def test_export_dataframe_to_excel_rejects_non_dataframe():
    with pytest.raises(TypeError):
        export_dataframe_to_excel([1, 2, 3])


# --------------------------------------------------
# export_eda_report_to_excel()
# --------------------------------------------------

def test_export_eda_report_to_excel_returns_bytes(sample_dataframe):
    result = export_eda_report_to_excel(sample_dataframe)

    assert isinstance(result, bytes)


def test_export_eda_report_to_excel_creates_valid_workbook(
    sample_dataframe,
):
    result = export_eda_report_to_excel(sample_dataframe)

    workbook = load_workbook(BytesIO(result))

    assert workbook.sheetnames


def test_export_eda_report_to_excel_contains_expected_sheets(
    sample_dataframe,
):
    result = export_eda_report_to_excel(sample_dataframe)

    workbook = load_workbook(BytesIO(result))

    expected_sheets = {
        "overview",
        "descriptive_statistics",
        "categorical_summary",
        "distribution_summary",
        "insights",
    }

    assert expected_sheets.issubset(
        set(workbook.sheetnames)
    )


def test_export_eda_report_to_excel_contains_categorical_counts(
    sample_dataframe,
):
    result = export_eda_report_to_excel(sample_dataframe)

    workbook = load_workbook(BytesIO(result))

    assert "category_counts" in workbook.sheetnames


def test_export_eda_report_to_excel_worksheets_have_data(
    sample_dataframe,
):
    result = export_eda_report_to_excel(sample_dataframe)

    workbook = load_workbook(BytesIO(result))

    for sheet_name in workbook.sheetnames:
        worksheet = workbook[sheet_name]

        assert worksheet.max_row >= 1
        assert worksheet.max_column >= 1


def test_export_eda_report_to_excel_rejects_non_dataframe():
    with pytest.raises(TypeError):
        export_eda_report_to_excel([1, 2, 3])


def test_export_eda_report_to_excel_handles_missing_values(
    sample_dataframe_with_missing_values,
):
    result = export_eda_report_to_excel(
        sample_dataframe_with_missing_values
    )

    workbook = load_workbook(BytesIO(result))

    assert "overview" in workbook.sheetnames
    assert "insights" in workbook.sheetnames
