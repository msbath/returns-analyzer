"""returns_analyzer package
"""
__version__ = "0.1.0"

from .data import fetch_yahoo, load_csv, save_csv
from .metrics import (
    arithmetic_returns,
    log_returns,
    cumulative_returns,
    rolling_volatility,
    sharpe_ratio,
    sortino_ratio,
    rolling_sharpe,
)
from .plots import (
    plot_cumulative_returns,
    plot_rolling_volatility,
    plot_returns_histogram,
    compare_assets_plot,
    plot_volatility_clusters,
    plot_rolling_sharpe,
    plot_returns_qq,
)
