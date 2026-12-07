import pandas as pd
import pytest

from modules.ingestion import (
    load_csv,
    load_excel,
    get_dataset_preview,
    get_dataset_shape,
    get_column_info,
    get_missing_value_summary,
    get_duplicate_summary,
    get_data_quality_summary,
)


# ============================================================
# 1. CSV FILE LOADING
# ============================================================

def test_load_csv(tmp_path):
    csv_file = tmp_path / "sample.csv"

    csv_file.write_text(
        "Name,Age,City\n"
        "Aarav,24,Delhi\n"
        "Saanvi,23,Bangalore\n",
        encoding="utf-8"
    )

    df = load_csv(csv_file)

    assert isinstance(df, pd.DataFrame)
    assert df.shape == (2, 3)
    assert list(df.columns) == ["Name", "Age", "City"]
    assert df.iloc[0]["Name"] == "Aarav"


# ============================================================
# 2. EXCEL FILE LOADING
# ============================================================

def test_load_excel(tmp_path):
    excel_file = tmp_path / "sample.xlsx"

    sample_df = pd.DataFrame({
        "Name": ["Aarav", "Saanvi"],
        "Age": [24, 23],
        "City": ["Delhi", "Bangalore"]
    })

    sample_df.to_excel(
        excel_file,
        index=False,
        engine="openpyxl"
    )

    df = load_excel(excel_file)

    assert isinstance(df, pd.DataFrame)
    assert df.shape == (2, 3)
    assert list(df.columns) == ["Name", "Age", "City"]
    assert df.iloc[0]["Name"] == "Aarav"


def test_load_excel_specific_sheet(tmp_path):
    excel_file = tmp_path / "multiple_sheets.xlsx"

    with pd.ExcelWriter(
        excel_file,
        engine="openpyxl"
    ) as writer:

        pd.DataFrame({
            "Name": ["Aarav"],
            "Age": [24]
        }).to_excel(
            writer,
            sheet_name="People",
            index=False
        )

        pd.DataFrame({
            "Product": ["Laptop"],
            "Price": [50000]
        }).to_excel(
            writer,
            sheet_name="Products",
            index=False
        )

    df = load_excel(
        excel_file,
        sheet_name="Products"
    )

    assert list(df.columns) == ["Product", "Price"]
    assert df.iloc[0]["Product"] == "Laptop"


# ============================================================
# 3. DATASET PREVIEW
# ============================================================

def test_get_dataset_preview():
    df = pd.DataFrame({
        "Name": ["Aarav", "Saanvi", "Rohan", "Priya", "Rahul"],
        "Age": [24, 23, 25, 22, 26]
    })

    preview = get_dataset_preview(df, rows=3)

    assert isinstance(preview, pd.DataFrame)
    assert preview.shape == (3, 2)
    assert len(preview) == 3


def test_get_dataset_preview_invalid_rows():
    df = pd.DataFrame({"A": [1, 2, 3]})

    with pytest.raises(ValueError):
        get_dataset_preview(df, rows=-1)


# ============================================================
# 4. DATASET DIMENSIONS
# ============================================================

def test_get_dataset_shape():
    df = pd.DataFrame({
        "Name": ["Aarav", "Saanvi"],
        "Age": [24, 23],
        "City": ["Delhi", "Bangalore"]
    })

    shape = get_dataset_shape(df)

    assert shape == {
        "rows": 2,
        "columns": 3
    }


# ============================================================
# 5. COLUMN NAMES AND DATA TYPES
# ============================================================

def test_get_column_info():
    df = pd.DataFrame({
        "Name": ["Aarav", "Saanvi", None],
        "Age": [24, 23, 25],
        "Salary": [30000.0, 40000.0, 50000.0]
    })

    column_info = get_column_info(df)

    assert isinstance(column_info, pd.DataFrame)
    assert list(column_info.columns) == [
        "column_name",
        "data_type",
        "non_null_count"
    ]

    assert column_info["column_name"].tolist() == [
        "Name", "Age", "Salary"
    ]

    assert column_info["non_null_count"].tolist() == [
        2, 3, 3
    ]


# ============================================================
# 6. MISSING-VALUE ANALYSIS
# ============================================================

def test_get_missing_value_summary():
    df = pd.DataFrame({
        "Name": ["Aarav", "Saanvi", None, "Rohan"],
        "Age": [24, None, 25, None],
        "City": ["Delhi", "Bangalore", "Mumbai", "Pune"]
    })

    summary = get_missing_value_summary(df)

    assert isinstance(summary, pd.DataFrame)

    assert summary["missing_count"].to_dict() == {
        "Name": 1,
        "Age": 2,
        "City": 0
    }

    assert summary["missing_percentage"].to_dict() == {
        "Name": 25.0,
        "Age": 50.0,
        "City": 0.0
    }


def test_get_missing_value_summary_empty_dataframe():
    df = pd.DataFrame(columns=["Name", "Age"])

    summary = get_missing_value_summary(df)

    assert summary["missing_count"].tolist() == [0, 0]
    assert summary["missing_percentage"].tolist() == [0.0, 0.0]


# ============================================================
# 7. DUPLICATE-RECORD DETECTION
# ============================================================

def test_get_duplicate_summary():
    df = pd.DataFrame({
        "Name": ["Aarav", "Saanvi", "Aarav", "Rohan"],
        "Age": [24, 23, 24, 25]
    })

    summary = get_duplicate_summary(df)

    assert summary == {
        "total_rows": 4,
        "duplicate_count": 1,
        "duplicate_percentage": 25.0
    }


def test_get_duplicate_summary_empty_dataframe():
    df = pd.DataFrame(columns=["Name", "Age"])

    summary = get_duplicate_summary(df)

    assert summary == {
        "total_rows": 0,
        "duplicate_count": 0,
        "duplicate_percentage": 0.0
    }


# ============================================================
# 8. DATA QUALITY SUMMARY
# ============================================================

def test_get_data_quality_summary():
    df = pd.DataFrame({
        "Name": ["Aarav", "Saanvi", "Aarav", "Rohan"],
        "Age": [24, None, 24, 25],
        "City": ["Delhi", "Bangalore", "Delhi", "Pune"]
    })

    summary = get_data_quality_summary(df)

    assert summary == {
        "total_rows": 4,
        "total_columns": 3,
        "total_cells": 12,
        "missing_values": 1,
        "duplicate_rows": 1,
        "completeness_percentage": 91.67
    }


def test_get_data_quality_summary_empty_dataframe():
    df = pd.DataFrame(columns=["Name", "Age"])

    summary = get_data_quality_summary(df)

    assert summary == {
        "total_rows": 0,
        "total_columns": 2,
        "total_cells": 0,
        "missing_values": 0,
        "duplicate_rows": 0,
        "completeness_percentage": 100.0
    }


# ============================================================
# INPUT VALIDATION
# ============================================================

@pytest.mark.parametrize(
    "function",
    [
        get_dataset_preview,
        get_dataset_shape,
        get_column_info,
        get_missing_value_summary,
        get_duplicate_summary,
        get_data_quality_summary,
    ]
)
def test_functions_reject_non_dataframe_input(function):
    with pytest.raises(TypeError):
        function([1, 2, 3])
