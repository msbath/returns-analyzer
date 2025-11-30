import pandas as pd

from returns_analyzer.metrics import log_returns, rolling_sharpe


def test_rolling_sharpe_basic():
    prices = pd.Series([100, 101, 102, 103, 104, 103, 105])
    r = log_returns(prices)
    rs = rolling_sharpe(r, window=3)
    # rolling_sharpe should have same index except first (window-1) rows are NaN
    assert rs.shape[0] == r.shape[0]
    # after enough observations, values should be finite
    assert rs.dropna().shape[0] > 0
