import pandas as pd
import pytest
import plotly.graph_objects as go

from modules.visualization import (
    create_bar_chart,
    create_line_chart,
    create_pie_chart,
    create_donut_chart,
    create_scatter_plot,
    create_histogram,
    create_box_plot,
    create_correlation_heatmap,
)


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "Category": ["A", "B", "C", "D"],
        "Sales": [100, 200, 150, 300],
        "Profit": [20, 50, 30, 80],
        "Quantity": [5, 10, 8, 15]
    })


@pytest.fixture
def categorical_df():
    return pd.DataFrame({
        "Category": ["A", "B", "C"],
        "Sales": [100, 200, 300]
    })


# --------------------------------------------------
# Bar Chart Tests
# --------------------------------------------------

def test_create_bar_chart(sample_df):
    fig = create_bar_chart(sample_df, "Category", "Sales")

    assert isinstance(fig, go.Figure)
    assert fig.layout.title.text == "Bar Chart"


def test_bar_chart_custom_title(sample_df):
    fig = create_bar_chart(
        sample_df, "Category", "Sales", "Sales Analysis"
    )

    assert fig.layout.title.text == "Sales Analysis"


# --------------------------------------------------
# Line Chart Tests
# --------------------------------------------------

def test_create_line_chart(sample_df):
    fig = create_line_chart(sample_df, "Category", "Sales")

    assert isinstance(fig, go.Figure)
    assert fig.layout.title.text == "Line Chart"


# --------------------------------------------------
# Pie Chart Tests
# --------------------------------------------------

def test_create_pie_chart(sample_df):
    fig = create_pie_chart(sample_df, "Category", "Sales")

    assert isinstance(fig, go.Figure)
    assert fig.data[0].type == "pie"
    assert fig.data[0].hole in (None,0) # Pie chart should not have a hole


# --------------------------------------------------
# Donut Chart Tests
# --------------------------------------------------

def test_create_donut_chart(sample_df):
    fig = create_donut_chart(sample_df, "Category", "Sales")

    assert isinstance(fig, go.Figure)
    assert fig.data[0].type == "pie"
    assert fig.data[0].hole == 0.5


# --------------------------------------------------
# Scatter Plot Tests
# --------------------------------------------------

def test_create_scatter_plot(sample_df):
    fig = create_scatter_plot(sample_df, "Sales", "Profit")

    assert isinstance(fig, go.Figure)
    assert fig.data[0].type == "scatter"


# --------------------------------------------------
# Histogram Tests
# --------------------------------------------------

def test_create_histogram(sample_df):
    fig = create_histogram(sample_df, "Sales")

    assert isinstance(fig, go.Figure)
    assert fig.data[0].type == "histogram"


# --------------------------------------------------
# Box Plot Tests
# --------------------------------------------------

def test_create_box_plot(sample_df):
    fig = create_box_plot(sample_df, "Sales")

    assert isinstance(fig, go.Figure)
    assert fig.data[0].type == "box"


# --------------------------------------------------
# Correlation Heatmap Tests
# --------------------------------------------------

def test_create_correlation_heatmap(sample_df):
    fig = create_correlation_heatmap(sample_df)

    assert isinstance(fig, go.Figure)
    assert fig.data[0].type == "heatmap"


def test_heatmap_requires_two_numeric_columns(categorical_df):
    with pytest.raises(ValueError):
        create_correlation_heatmap(categorical_df)


def test_heatmap_ignores_categorical_columns():
    df = pd.DataFrame({
        "Category": ["A", "B", "C"],
        "Sales": [100, 200, 300],
        "Profit": [20, 40, 60]
    })

    fig = create_correlation_heatmap(df)

    assert isinstance(fig, go.Figure)
    assert fig.data[0].type == "heatmap"


# --------------------------------------------------
# DataFrame Validation Tests
# --------------------------------------------------

@pytest.mark.parametrize(
    "chart_function,args",
    [
        (create_bar_chart, ("Category", "Sales")),
        (create_line_chart, ("Category", "Sales")),
        (create_pie_chart, ("Category", "Sales")),
        (create_donut_chart, ("Category", "Sales")),
        (create_scatter_plot, ("Sales", "Profit")),
        (create_histogram, ("Sales",)),
        (create_box_plot, ("Sales",)),
        (create_correlation_heatmap, ()),
    ]
)
def test_rejects_non_dataframe(chart_function, args):
    with pytest.raises(TypeError):
        chart_function([1, 2, 3], *args)


@pytest.mark.parametrize(
    "chart_function,args",
    [
        (create_bar_chart, ("Category", "Sales")),
        (create_line_chart, ("Category", "Sales")),
        (create_pie_chart, ("Category", "Sales")),
        (create_donut_chart, ("Category", "Sales")),
        (create_scatter_plot, ("Sales", "Profit")),
        (create_histogram, ("Sales",)),
        (create_box_plot, ("Sales",)),
        (create_correlation_heatmap, ()),
    ]
)
def test_rejects_empty_dataframe(chart_function, args):
    with pytest.raises(ValueError):
        chart_function(pd.DataFrame(), *args)


# --------------------------------------------------
# Column Validation Tests
# --------------------------------------------------

@pytest.mark.parametrize(
    "chart_function,args",
    [
        (create_bar_chart, ("Invalid", "Sales")),
        (create_line_chart, ("Category", "Invalid")),
        (create_pie_chart, ("Invalid", "Sales")),
        (create_donut_chart, ("Category", "Invalid")),
        (create_scatter_plot, ("Invalid", "Profit")),
        (create_histogram, ("Invalid",)),
        (create_box_plot, ("Invalid",)),
    ]
)
def test_rejects_invalid_columns(sample_df, chart_function, args):
    with pytest.raises(ValueError):
        chart_function(sample_df, *args)


# --------------------------------------------------
# Numeric Column Validation Tests
# --------------------------------------------------

def test_bar_chart_requires_numeric_y():
    df = pd.DataFrame({
        "Category": ["A", "B"],
        "Sales": ["100", "200"]
    })

    with pytest.raises(TypeError):
        create_bar_chart(df, "Category", "Sales")


def test_line_chart_requires_numeric_y():
    df = pd.DataFrame({
        "Category": ["A", "B"],
        "Sales": ["100", "200"]
    })

    with pytest.raises(TypeError):
        create_line_chart(df, "Category", "Sales")


def test_pie_chart_requires_numeric_values():
    df = pd.DataFrame({
        "Category": ["A", "B"],
        "Sales": ["100", "200"]
    })

    with pytest.raises(TypeError):
        create_pie_chart(df, "Category", "Sales")


def test_donut_chart_requires_numeric_values():
    df = pd.DataFrame({
        "Category": ["A", "B"],
        "Sales": ["100", "200"]
    })

    with pytest.raises(TypeError):
        create_donut_chart(df, "Category", "Sales")


def test_scatter_plot_requires_numeric_columns():
    df = pd.DataFrame({
        "Sales": ["100", "200"],
        "Profit": [20, 40]
    })

    with pytest.raises(TypeError):
        create_scatter_plot(df, "Sales", "Profit")


def test_histogram_requires_numeric_column():
    df = pd.DataFrame({
        "Sales": ["100", "200"]
    })

    with pytest.raises(TypeError):
        create_histogram(df, "Sales")


def test_box_plot_requires_numeric_column():
    df = pd.DataFrame({
        "Sales": ["100", "200"]
    })

    with pytest.raises(TypeError):
        create_box_plot(df, "Sales")
