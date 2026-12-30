import pandas as pd

from st_aggrid.grid_options_builder import GridOptionsBuilder


def test_from_dataframe_keeps_default_auto_size_strategy():
    builder = GridOptionsBuilder.from_dataframe(pd.DataFrame({"value": [1]}))

    assert builder.build()["autoSizeStrategy"] == {"type": "fitGridWidth"}


def test_from_dataframe_preserves_custom_auto_size_strategy():
    strategy = {"type": "fitCellContents", "skipHeader": True}
    builder = GridOptionsBuilder.from_dataframe(
        pd.DataFrame({"value": [1]}),
        autoSizeStrategy=strategy,
    )

    assert builder.build()["autoSizeStrategy"] == strategy


def test_from_dataframe_can_disable_default_auto_size_strategy():
    builder = GridOptionsBuilder.from_dataframe(
        pd.DataFrame({"value": [1]}),
        autoSizeStrategy=None,
    )

    assert "autoSizeStrategy" not in builder.build()
