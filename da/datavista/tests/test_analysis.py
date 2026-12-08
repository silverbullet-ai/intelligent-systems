import pandas as pd
import pytest

from modules.analysis import (
    calculate_sum,
    calculate_mean,
    calculate_median,
    calculate_mode,
    calculate_min,
    calculate_max,
    get_count,
    get_distinct_count,
    calculate_variance,
    calculate_standard_deviation,
    group_by,
)


# ============================================================
# 1. SUM
# ============================================================

def test_calculate_sum():
    series = pd.Series([10, 20, 30, 40])

    assert calculate_sum(series) == 100


def test_calculate_sum_with_missing_values():
    series = pd.Series([10, 20, None, 40])

    assert calculate_sum(series) == 70


# ============================================================
# 2. MEAN
# ============================================================

def test_calculate_mean():
    series = pd.Series([10, 20, 30, 40])

    assert calculate_mean(series) == 25


def test_calculate_mean_with_missing_values():
    series = pd.Series([10, 20, None, 40])

    assert calculate_mean(series) == pytest.approx(23.3333333)


# ============================================================
# 3. MEDIAN
# ============================================================

def test_calculate_median():
    series = pd.Series([10, 20, 30, 40, 50])

    assert calculate_median(series) == 30


def test_calculate_median_even_number_of_values():
    series = pd.Series([10, 20, 30, 40])

    assert calculate_median(series) == 25


# ============================================================
# 4. MODE
# ============================================================

def test_calculate_mode():
    series = pd.Series([10, 20, 20, 30, 40])

    assert calculate_mode(series) == [20]


def test_calculate_mode_multiple_values():
    series = pd.Series([10, 10, 20, 20, 30])

    assert calculate_mode(series) == [10, 20]


def test_calculate_mode_with_missing_values():
    series = pd.Series([10, 10, 20, None])

    assert calculate_mode(series) == [10]


# ============================================================
# 5. MINIMUM
# ============================================================

def test_calculate_min():
    series = pd.Series([40, 10, 30, 20])

    assert calculate_min(series) == 10


def test_calculate_min_with_missing_values():
    series = pd.Series([40, None, 10, 30])

    assert calculate_min(series) == 10


# ============================================================
# 6. MAXIMUM
# ============================================================

def test_calculate_max():
    series = pd.Series([40, 10, 30, 20])

    assert calculate_max(series) == 40


def test_calculate_max_with_missing_values():
    series = pd.Series([40, None, 10, 30])

    assert calculate_max(series) == 40


# ============================================================
# 7. COUNT
# ============================================================

def test_get_count():
    series = pd.Series([10, 20, 30, 40])

    assert get_count(series) == 4


def test_get_count_with_missing_values():
    series = pd.Series([10, 20, None, 40])

    assert get_count(series) == 3


# ============================================================
# 8. DISTINCT COUNT
# ============================================================

def test_get_distinct_count():
    series = pd.Series([10, 20, 20, 30, 30])

    assert get_distinct_count(series) == 3


def test_get_distinct_count_with_missing_values():
    series = pd.Series([10, 20, 20, None])

    assert get_distinct_count(series) == 2


def test_get_distinct_count_including_missing_values():
    series = pd.Series([10, 20, 20, None])

    assert get_distinct_count(series, dropna=False) == 3


# ============================================================
# 9. VARIANCE
# ============================================================

def test_calculate_variance():
    series = pd.Series([1, 2, 3, 4, 5])

    assert calculate_variance(series) == pytest.approx(2.5)


def test_calculate_population_variance():
    series = pd.Series([1, 2, 3, 4, 5])

    assert calculate_variance(series, ddof=0) == pytest.approx(2.0)


def test_calculate_variance_invalid_ddof():
    series = pd.Series([1, 2, 3])

    with pytest.raises(ValueError):
        calculate_variance(series, ddof=-1)


# ============================================================
# 10. STANDARD DEVIATION
# ============================================================

def test_calculate_standard_deviation():
    series = pd.Series([1, 2, 3, 4, 5])

    assert calculate_standard_deviation(series) == pytest.approx(
        1.58113883
    )


def test_calculate_population_standard_deviation():
    series = pd.Series([1, 2, 3, 4, 5])

    assert calculate_standard_deviation(
        series,
        ddof=0
    ) == pytest.approx(1.41421356)


def test_calculate_standard_deviation_invalid_ddof():
    series = pd.Series([1, 2, 3])

    with pytest.raises(ValueError):
        calculate_standard_deviation(series, ddof=-1)


# ============================================================
# 11. GROUP-BY AGGREGATION
# ============================================================

def test_group_by_sum():
    df = pd.DataFrame({
        "Category": ["A", "A", "B", "B"],
        "Sales": [100, 200, 300, 400]
    })

    result = group_by(
        df,
        group_column="Category",
        value_column="Sales",
        aggregation="sum"
    )

    expected = pd.DataFrame({
        "Category": ["A", "B"],
        "sum_Sales": [300, 700]
    })

    pd.testing.assert_frame_equal(result, expected)


def test_group_by_mean():
    df = pd.DataFrame({
        "Category": ["A", "A", "B", "B"],
        "Sales": [100, 200, 300, 400]
    })

    result = group_by(
        df,
        "Category",
        "Sales",
        "mean"
    )

    expected = pd.DataFrame({
        "Category": ["A", "B"],
        "mean_Sales": [150.0, 350.0]
    })

    pd.testing.assert_frame_equal(result, expected)


def test_group_by_count():
    df = pd.DataFrame({
        "Category": ["A", "A", "B", "B"],
        "Sales": [100, None, 300, 400]
    })

    result = group_by(
        df,
        "Category",
        "Sales",
        "count"
    )

    expected = pd.DataFrame({
        "Category": ["A", "B"],
        "count_Sales": [1, 2]
    })

    pd.testing.assert_frame_equal(result, expected)


def test_group_by_invalid_group_column():
    df = pd.DataFrame({
        "Category": ["A", "B"],
        "Sales": [100, 200]
    })

    with pytest.raises(ValueError):
        group_by(df, "Region", "Sales")


def test_group_by_invalid_value_column():
    df = pd.DataFrame({
        "Category": ["A", "B"],
        "Sales": [100, 200]
    })

    with pytest.raises(ValueError):
        group_by(df, "Category", "Profit")


def test_group_by_unsupported_aggregation():
    df = pd.DataFrame({
        "Category": ["A", "B"],
        "Sales": [100, 200]
    })

    with pytest.raises(ValueError):
        group_by(df, "Category", "Sales", "variance")


def test_group_by_non_numeric_mean():
    df = pd.DataFrame({
        "Category": ["A", "B"],
        "Product": ["Laptop", "Mobile"]
    })

    with pytest.raises(TypeError):
        group_by(df, "Category", "Product", "mean")


# ============================================================
# INPUT VALIDATION
# ============================================================

@pytest.mark.parametrize(
    "function",
    [
        calculate_sum,
        calculate_mean,
        calculate_median,
        calculate_variance,
        calculate_standard_deviation,
    ]
)
def test_numeric_functions_reject_non_numeric_data(function):
    series = pd.Series(["A", "B", "C"])

    with pytest.raises(TypeError):
        function(series)


@pytest.mark.parametrize(
    "function",
    [
        calculate_sum,
        calculate_mean,
        calculate_median,
        calculate_mode,
        calculate_min,
        calculate_max,
        get_count,
        get_distinct_count,
        calculate_variance,
        calculate_standard_deviation,
    ]
)
def test_series_functions_reject_non_series_input(function):
    with pytest.raises(TypeError):
        function([10, 20, 30])


def test_group_by_rejects_non_dataframe_input():
    with pytest.raises(TypeError):
        group_by(
            [("A", 100)],
            "Category",
            "Sales"
        )
