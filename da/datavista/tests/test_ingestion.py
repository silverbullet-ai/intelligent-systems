import pandas as pd

from modules.ingestion import load_csv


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