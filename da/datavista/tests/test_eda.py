import numpy as np
import pandas as pd
import pytest

from modules.eda import (
    get_eda_overview,
    get_descriptive_statistics,
    get_categorical_summary,
    get_value_counts,
    get_distribution_summary,
    get_column_relationships,
    get_eda_insights,
    generate_eda_report,
)


# --------------------------------------------------
# Fixtures
# --------------------------------------------------

@pytest.fixture
def sample_dataframe():
    return pd.DataFrame({
        "sales": [100, 200, 300, 400, 500],
        "profit": [10, 20, 30, 40, 50],
        "category": ["A", "B", "A", "B", "A"],
        "region": ["North", "South", "North", "South", "East"],
    })


@pytest.fixture
def dataframe_with_missing_values():
    return pd.DataFrame({
        "sales": [100, np.nan, 300, 400],
        "category": ["A", "B", None, "A"],
    })


@pytest.fixture
def dataframe_with_duplicates():
    return pd.DataFrame({
        "sales": [100, 200, 100, 300],
        "category": ["A", "B", "A", "C"],
    })


# --------------------------------------------------
# 1. EDA Overview Tests
# --------------------------------------------------

def test_get_eda_overview(sample_dataframe):
    result = get_eda_overview(sample_dataframe)

    assert result["rows"] == 5
    assert result["columns"] == 4
    assert result["shape"] == (5, 4)


def test_get_eda_overview_column_names(sample_dataframe):
    result = get_eda_overview(sample_dataframe)

    assert result["column_names"] == [
        "sales",
        "profit",
        "category",
        "region",
    ]


def test_get_eda_overview_column_types(sample_dataframe):
    result = get_eda_overview(sample_dataframe)

    assert "sales" in result["numeric_columns"]
    assert "profit" in result["numeric_columns"]
    assert "category" in result["categorical_columns"]
    assert "region" in result["categorical_columns"]


def test_get_eda_overview_missing_values(
    dataframe_with_missing_values
):
    result = get_eda_overview(dataframe_with_missing_values)

    assert result["total_missing_values"] == 2
    assert result["missing_values"]["sales"] == 1
    assert result["missing_values"]["category"] == 1


def test_get_eda_overview_duplicates(dataframe_with_duplicates):
    result = get_eda_overview(dataframe_with_duplicates)

    assert result["duplicate_rows"] == 1


def test_get_eda_overview_memory_usage(sample_dataframe):
    result = get_eda_overview(sample_dataframe)

    assert isinstance(result["memory_usage_bytes"], int)
    assert result["memory_usage_bytes"] > 0


# --------------------------------------------------
# 2. Descriptive Statistics Tests
# --------------------------------------------------

def test_get_descriptive_statistics(sample_dataframe):
    result = get_descriptive_statistics(sample_dataframe)

    assert isinstance(result, pd.DataFrame)
    assert "sales" in result.index
    assert "profit" in result.index


def test_get_descriptive_statistics_mean(sample_dataframe):
    result = get_descriptive_statistics(sample_dataframe)

    assert result.loc["sales", "mean"] == pytest.approx(300)


def test_get_descriptive_statistics_median(sample_dataframe):
    result = get_descriptive_statistics(sample_dataframe)

    assert result.loc["sales", "50%"] == pytest.approx(300)


def test_get_descriptive_statistics_no_numeric_columns():
    df = pd.DataFrame({
        "category": ["A", "B", "C"],
    })

    with pytest.raises(ValueError):
        get_descriptive_statistics(df)


# --------------------------------------------------
# 3. Categorical Summary Tests
# --------------------------------------------------

def test_get_categorical_summary(sample_dataframe):
    result = get_categorical_summary(sample_dataframe)

    assert isinstance(result, pd.DataFrame)
    assert "category" in result["column"].tolist()
    assert "region" in result["column"].tolist()


def test_get_categorical_summary_unique_count(sample_dataframe):
    result = get_categorical_summary(sample_dataframe)

    category_summary = result[
        result["column"] == "category"
    ].iloc[0]

    assert category_summary["unique"] == 2


def test_get_categorical_summary_top_value(sample_dataframe):
    result = get_categorical_summary(sample_dataframe)

    category_summary = result[
        result["column"] == "category"
    ].iloc[0]

    assert category_summary["top"] == "A"
    assert category_summary["frequency"] == 3


def test_get_categorical_summary_missing_values(
    dataframe_with_missing_values
):
    result = get_categorical_summary(
        dataframe_with_missing_values
    )

    category_summary = result[
        result["column"] == "category"
    ].iloc[0]

    assert category_summary["missing"] == 1


def test_get_categorical_summary_no_categorical_columns():
    df = pd.DataFrame({
        "sales": [100, 200, 300],
    })

    result = get_categorical_summary(df)

    assert result.empty
    assert list(result.columns) == [
        "column",
        "count",
        "missing",
        "unique",
        "top",
        "frequency",
    ]


# --------------------------------------------------
# 4. Value Counts Tests
# --------------------------------------------------

def test_get_value_counts():
    series = pd.Series(["A", "B", "A", "C", "A"])

    result = get_value_counts(series)

    assert result.iloc[0]["value"] == "A"
    assert result.iloc[0]["count"] == 3


def test_get_value_counts_percentage():
    series = pd.Series(["A", "B", "A", "C", "A"])

    result = get_value_counts(series)

    assert result.iloc[0]["percentage"] == pytest.approx(60)


def test_get_value_counts_missing_values():
    series = pd.Series(["A", "B", None, "A"])

    result = get_value_counts(series)

    assert result["count"].sum() == 4
    assert result["percentage"].sum() == pytest.approx(100)


def test_get_value_counts_empty_series():
    series = pd.Series([], dtype=object)

    result = get_value_counts(series)

    assert result.empty
    assert list(result.columns) == [
        "value",
        "count",
        "percentage",
    ]


# --------------------------------------------------
# 5. Distribution Summary Tests
# --------------------------------------------------

def test_get_distribution_summary(sample_dataframe):
    result = get_distribution_summary(sample_dataframe)

    assert isinstance(result, pd.DataFrame)
    assert "sales" in result["column"].tolist()
    assert "profit" in result["column"].tolist()


def test_get_distribution_summary_iqr(sample_dataframe):
    result = get_distribution_summary(sample_dataframe)

    sales_summary = result[
        result["column"] == "sales"
    ].iloc[0]

    assert sales_summary["q1"] == pytest.approx(200)
    assert sales_summary["q3"] == pytest.approx(400)
    assert sales_summary["iqr"] == pytest.approx(200)


def test_get_distribution_summary_mean(sample_dataframe):
    result = get_distribution_summary(sample_dataframe)

    sales_summary = result[
        result["column"] == "sales"
    ].iloc[0]

    assert sales_summary["mean"] == pytest.approx(300)


def test_get_distribution_summary_all_missing_numeric_column():
    df = pd.DataFrame({
        "sales": [np.nan, np.nan, np.nan],
        "profit": [10, 20, 30],
    })

    result = get_distribution_summary(df)

    sales_summary = result[
        result["column"] == "sales"
    ].iloc[0]

    assert pd.isna(sales_summary["mean"])
    assert pd.isna(sales_summary["iqr"])


def test_get_distribution_summary_no_numeric_columns():
    df = pd.DataFrame({
        "category": ["A", "B", "C"],
    })

    with pytest.raises(ValueError):
        get_distribution_summary(df)


# --------------------------------------------------
# 6. Column Relationship Tests
# --------------------------------------------------

def test_get_column_relationships(sample_dataframe):
    result = get_column_relationships(
        sample_dataframe,
        "category",
        "sales",
    )

    assert isinstance(result, pd.DataFrame)
    assert "category" in result.columns
    assert "mean" in result.columns
    assert "median" in result.columns


def test_get_column_relationships_group_means(sample_dataframe):
    result = get_column_relationships(
        sample_dataframe,
        "category",
        "sales",
    )

    category_a = result[
        result["category"] == "A"
    ].iloc[0]

    assert category_a["mean"] == pytest.approx(300)


def test_get_column_relationships_invalid_category(sample_dataframe):
    with pytest.raises(TypeError):
        get_column_relationships(
            sample_dataframe,
            "sales",
            "profit",
        )


def test_get_column_relationships_invalid_numeric(sample_dataframe):
    with pytest.raises(TypeError):
        get_column_relationships(
            sample_dataframe,
            "category",
            "region",
        )


def test_get_column_relationships_missing_column(sample_dataframe):
    with pytest.raises(ValueError):
        get_column_relationships(
            sample_dataframe,
            "category",
            "revenue",
        )


# --------------------------------------------------
# 7. EDA Insights Tests
# --------------------------------------------------

def test_get_eda_insights_missing_values(
    dataframe_with_missing_values
):
    result = get_eda_insights(dataframe_with_missing_values)

    assert any(
        "missing values" in insight
        for insight in result
    )


def test_get_eda_insights_duplicates(dataframe_with_duplicates):
    result = get_eda_insights(dataframe_with_duplicates)

    assert any(
        "duplicate rows" in insight
        for insight in result
    )


def test_get_eda_insights_constant_column():
    df = pd.DataFrame({
        "sales": [100, 200, 300],
        "status": ["Active", "Active", "Active"],
    })

    result = get_eda_insights(df)

    assert any(
        "status" in insight and "one unique value" in insight
        for insight in result
    )


def test_get_eda_insights_positive_skew():
    df = pd.DataFrame({
        "sales": [1, 2, 3, 4, 10, 50, 100],
    })

    result = get_eda_insights(df)

    assert any(
        "positively skewed" in insight
        for insight in result
    )


def test_get_eda_insights_no_missing_values(sample_dataframe):
    result = get_eda_insights(sample_dataframe)

    assert any(
        "no missing values" in insight
        for insight in result
    )


# --------------------------------------------------
# 8. Complete EDA Report Tests
# --------------------------------------------------

def test_generate_eda_report(sample_dataframe):
    result = generate_eda_report(sample_dataframe)

    assert isinstance(result, dict)

    assert "overview" in result
    assert "descriptive_statistics" in result
    assert "categorical_summary" in result
    assert "categorical_value_counts" in result
    assert "distribution_summary" in result
    assert "insights" in result


def test_generate_eda_report_overview(sample_dataframe):
    result = generate_eda_report(sample_dataframe)

    assert result["overview"]["rows"] == 5
    assert result["overview"]["columns"] == 4


def test_generate_eda_report_value_counts(sample_dataframe):
    result = generate_eda_report(sample_dataframe)

    assert "category" in result["categorical_value_counts"]

    category_counts = result["categorical_value_counts"]["category"]

    assert category_counts.iloc[0]["value"] == "A"


def test_generate_eda_report_numeric_only():
    df = pd.DataFrame({
        "sales": [100, 200, 300],
        "profit": [10, 20, 30],
    })

    result = generate_eda_report(df)

    assert result["descriptive_statistics"].shape[0] == 2
    assert result["categorical_summary"].empty
    assert result["categorical_value_counts"] == {}


def test_generate_eda_report_categorical_only():
    df = pd.DataFrame({
        "category": ["A", "B", "A"],
        "region": ["North", "South", "East"],
    })

    result = generate_eda_report(df)

    assert result["descriptive_statistics"].empty
    assert result["distribution_summary"].empty
    assert not result["categorical_summary"].empty


# --------------------------------------------------
# Validation Tests
# --------------------------------------------------

def test_get_eda_overview_invalid_input():
    with pytest.raises(TypeError):
        get_eda_overview([1, 2, 3])


def test_get_eda_overview_empty_dataframe():
    with pytest.raises(ValueError):
        get_eda_overview(pd.DataFrame())


def test_get_value_counts_invalid_input():
    with pytest.raises(TypeError):
        get_value_counts(["A", "B", "C"])


def test_get_descriptive_statistics_invalid_input():
    with pytest.raises(TypeError):
        get_descriptive_statistics([1, 2, 3])


def test_get_eda_insights_empty_dataframe():
    with pytest.raises(ValueError):
        get_eda_insights(pd.DataFrame())


def test_generate_eda_report_invalid_input():
    with pytest.raises(TypeError):
        generate_eda_report([1, 2, 3])


def test_generate_eda_report_empty_dataframe():
    with pytest.raises(ValueError):
        generate_eda_report(pd.DataFrame())
