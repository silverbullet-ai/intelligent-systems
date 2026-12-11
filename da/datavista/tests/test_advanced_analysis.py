import numpy as np
import pandas as pd
import pytest

from modules.advanced_analysis import (
    calculate_percentile,
    calculate_quartiles,
    calculate_iqr,
    detect_outliers,
    calculate_skewness,
    calculate_kurtosis,
    calculate_correlation,
    get_correlation_matrix,
)


# --------------------------------------------------
# Fixtures
# --------------------------------------------------

@pytest.fixture
def numeric_series():
    return pd.Series([10, 20, 30, 40, 50])


@pytest.fixture
def outlier_series():
    return pd.Series([10, 12, 14, 15, 16, 18, 100])


@pytest.fixture
def sample_dataframe():
    return pd.DataFrame({
        "sales": [100, 200, 300, 400, 500],
        "profit": [10, 20, 30, 40, 50],
        "category": ["A", "B", "A", "B", "A"],
    })


# --------------------------------------------------
# Percentile Tests
# --------------------------------------------------

def test_calculate_percentile(numeric_series):
    assert calculate_percentile(numeric_series, 50) == 30


def test_calculate_percentile_zero(numeric_series):
    assert calculate_percentile(numeric_series, 0) == 10


def test_calculate_percentile_hundred(numeric_series):
    assert calculate_percentile(numeric_series, 100) == 50


def test_calculate_percentile_invalid_value(numeric_series):
    with pytest.raises(ValueError):
        calculate_percentile(numeric_series, 110)


def test_calculate_percentile_negative_value(numeric_series):
    with pytest.raises(ValueError):
        calculate_percentile(numeric_series, -10)


def test_calculate_percentile_boolean(numeric_series):
    with pytest.raises(ValueError):
        calculate_percentile(numeric_series, True)


# --------------------------------------------------
# Quartile Tests
# --------------------------------------------------

def test_calculate_quartiles(numeric_series):
    result = calculate_quartiles(numeric_series)

    assert result["Q1"] == 20
    assert result["Q2"] == 30
    assert result["Q3"] == 40


# --------------------------------------------------
# IQR Tests
# --------------------------------------------------

def test_calculate_iqr(numeric_series):
    assert calculate_iqr(numeric_series) == 20


# --------------------------------------------------
# Outlier Detection Tests
# --------------------------------------------------

def test_detect_outliers(outlier_series):
    result = detect_outliers(outlier_series)

    assert result["outlier_count"] == 1
    assert result["outliers"].tolist() == [100]


def test_detect_outliers_no_outliers(numeric_series):
    result = detect_outliers(numeric_series)

    assert result["outlier_count"] == 0
    assert result["outliers"].empty


def test_detect_outliers_bounds(outlier_series):
    result = detect_outliers(outlier_series)

    assert result["lower_bound"] == pytest.approx(7.0)
    assert result["upper_bound"] == pytest.approx(23.0)


# --------------------------------------------------
# Skewness Tests
# --------------------------------------------------

def test_calculate_skewness():
    series = pd.Series([1, 2, 3, 4, 10])

    result = calculate_skewness(series)

    assert result > 0


def test_calculate_skewness_insufficient_values():
    series = pd.Series([1, 2])

    with pytest.raises(ValueError):
        calculate_skewness(series)


# --------------------------------------------------
# Kurtosis Tests
# --------------------------------------------------

def test_calculate_kurtosis():
    series = pd.Series([1, 2, 3, 4, 10, 15])

    result = calculate_kurtosis(series)

    assert isinstance(result, float)


def test_calculate_kurtosis_insufficient_values():
    series = pd.Series([1, 2, 3])

    with pytest.raises(ValueError):
        calculate_kurtosis(series)


# --------------------------------------------------
# Correlation Tests
# --------------------------------------------------

def test_calculate_pearson_correlation():
    series1 = pd.Series([1, 2, 3, 4, 5])
    series2 = pd.Series([2, 4, 6, 8, 10])

    result = calculate_correlation(series1, series2)

    assert result == pytest.approx(1.0)


def test_calculate_spearman_correlation():
    series1 = pd.Series([1, 2, 3, 4, 5])
    series2 = pd.Series([10, 20, 30, 40, 50])

    result = calculate_correlation(
        series1,
        series2,
        method="spearman"
    )

    assert result == pytest.approx(1.0)


def test_calculate_correlation_invalid_method():
    series1 = pd.Series([1, 2, 3])
    series2 = pd.Series([3, 2, 1])

    with pytest.raises(ValueError):
        calculate_correlation(series1, series2, method="invalid")


def test_calculate_correlation_different_lengths():
    series1 = pd.Series([1, 2, 3])
    series2 = pd.Series([1, 2])

    with pytest.raises(ValueError):
        calculate_correlation(series1, series2)


def test_calculate_correlation_constant_series():
    series1 = pd.Series([1, 1, 1])
    series2 = pd.Series([2, 3, 4])

    with pytest.raises(ValueError):
        calculate_correlation(series1, series2)


def test_calculate_correlation_missing_values():
    series1 = pd.Series([1, 2, 3, np.nan, 5])
    series2 = pd.Series([2, 4, 6, 8, 10])

    result = calculate_correlation(series1, series2)

    assert result == pytest.approx(1.0)


# --------------------------------------------------
# Correlation Matrix Tests
# --------------------------------------------------

def test_get_correlation_matrix(sample_dataframe):
    result = get_correlation_matrix(sample_dataframe)

    assert isinstance(result, pd.DataFrame)
    assert "sales" in result.columns
    assert "profit" in result.columns
    assert "category" not in result.columns


def test_get_correlation_matrix_values(sample_dataframe):
    result = get_correlation_matrix(sample_dataframe)

    assert result.loc["sales", "profit"] == pytest.approx(1.0)


def test_get_correlation_matrix_insufficient_numeric_columns():
    df = pd.DataFrame({
        "sales": [100, 200, 300],
        "category": ["A", "B", "C"],
    })

    with pytest.raises(ValueError):
        get_correlation_matrix(df)


# --------------------------------------------------
# Validation Tests
# --------------------------------------------------

def test_calculate_percentile_invalid_series_type():
    with pytest.raises(TypeError):
        calculate_percentile([1, 2, 3], 50)


def test_calculate_quartiles_non_numeric():
    series = pd.Series(["A", "B", "C"])

    with pytest.raises(TypeError):
        calculate_quartiles(series)


def test_calculate_iqr_empty_series():
    series = pd.Series([], dtype=float)

    with pytest.raises(ValueError):
        calculate_iqr(series)


def test_detect_outliers_non_numeric():
    series = pd.Series(["A", "B", "C"])

    with pytest.raises(TypeError):
        detect_outliers(series)


def test_get_correlation_matrix_invalid_dataframe():
    with pytest.raises(TypeError):
        get_correlation_matrix([1, 2, 3])


def test_get_correlation_matrix_empty_dataframe():
    with pytest.raises(ValueError):
        get_correlation_matrix(pd.DataFrame())
