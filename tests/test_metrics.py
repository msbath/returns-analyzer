import pandas as pd
import numpy as np

from returns_analyzer.metrics import arithmetic_returns, log_returns, cumulative_returns


def test_arithmetic_and_log_returns():
    prices = pd.Series([100.0, 110.0, 105.0])
    ar = arithmetic_returns(prices).squeeze()
    lr = log_returns(prices).squeeze()

    assert np.isclose(ar.iloc[0], 0.10)
    assert np.isclose(ar.iloc[1], -0.045454545454545456)
    # log returns approx equal to arithmetic for small returns
    assert np.isclose(lr.iloc[0], np.log(1.10))


def test_cumulative_returns():
    r = pd.Series([0.1, -0.05])
    cum = cumulative_returns(r).squeeze()
    assert np.isclose(cum.iloc[-1], (1 + 0.1) * (1 - 0.05) - 1)
