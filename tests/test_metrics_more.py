import pandas as pd
import numpy as np

from returns_analyzer.metrics import sharpe_ratio, sortino_ratio, summary_metrics, log_returns


def test_sharpe_simple():
    # create a constant positive return series
    r = pd.Series([0.001, 0.002, 0.0015, 0.0025])
    sr = sharpe_ratio(r, risk_free=0.0, periods_per_year=252)
    # compute expected manually
    mean_ann = r.mean() * 252
    std_ann = r.std() * np.sqrt(252)
    expected = mean_ann / std_ann
    assert np.isclose(sr, expected)


def test_sortino_with_no_downside():
    r = pd.Series([0.01, 0.02, 0.015])
    so = sortino_ratio(r, mar=0.0)
    # with no negative returns vs MAR, downside deviation is zero -> sortino should be inf or nan
    assert (np.isinf(so) or np.isnan(so))


def test_summary_metrics_dataframe():
    dates = pd.date_range('2020-01-01', periods=5, freq='D')
    prices = pd.DataFrame({'A': [100, 101, 102, 104, 103], 'B': [50, 51, 52, 51, 52]}, index=dates)
    summary = summary_metrics(prices)
    assert 'annual_return' in summary.columns
    assert 'sharpe' in summary.columns
    assert 'sortino' in summary.columns
