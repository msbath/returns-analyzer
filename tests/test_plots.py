import pandas as pd

from returns_analyzer.plots import plot_returns_qq


def test_plot_returns_qq_smoke():
    s = pd.Series([0.01, -0.02, 0.015, 0.0, -0.005, 0.02])
    ax = plot_returns_qq(s)
    # basic smoke: returned Axes should exist
    assert ax is not None
