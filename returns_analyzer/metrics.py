"""Metrics and return calculations for financial time series
"""
from typing import Union

import numpy as np
import pandas as pd


def _to_frame(x: Union[pd.Series, pd.DataFrame]) -> pd.DataFrame:
    if isinstance(x, pd.Series):
        return x.to_frame()
    return x


def arithmetic_returns(prices: Union[pd.Series, pd.DataFrame]) -> pd.DataFrame:
    """Compute simple (arithmetic) returns: pct_change()."""
    df = _to_frame(prices)
    return df.pct_change().dropna()


def log_returns(prices: Union[pd.Series, pd.DataFrame]) -> pd.DataFrame:
    """Compute logarithmic returns: log(p_t / p_{t-1})."""
    df = _to_frame(prices)
    return np.log(df / df.shift(1)).dropna()


def cumulative_returns(returns: Union[pd.Series, pd.DataFrame]) -> pd.DataFrame:
    """Cumulative returns from periodic returns series."""
    r = _to_frame(returns)
    return (1 + r).cumprod() - 1


def rolling_volatility(returns: Union[pd.Series, pd.DataFrame], window: int = 21, annualize: bool = True, periods_per_year: int = 252) -> pd.DataFrame:
    """Rolling volatility (std dev) of returns.

    By default window=21 (~monthly). If `annualize` is True multiplies by sqrt(periods_per_year).
    """
    r = _to_frame(returns)
    vol = r.rolling(window=window).std()
    if annualize:
        vol = vol * np.sqrt(periods_per_year)
    return vol


def sharpe_ratio(returns: Union[pd.Series, pd.DataFrame], risk_free: float = 0.0, periods_per_year: int = 252) -> pd.Series:
    """Annualized Sharpe ratio for returns series.

    Returns a pandas Series indexed by asset (column). If input is a Series, returns a single-value Series.
    If standard deviation is zero the ratio will be NaN.
    """
    r = _to_frame(returns)
    mean_ann = r.mean() * periods_per_year
    std_ann = r.std() * np.sqrt(periods_per_year)
    with np.errstate(divide='ignore', invalid='ignore'):
        sr = (mean_ann - risk_free) / std_ann
    # ensure Series
    return sr.squeeze()


def sortino_ratio(returns: Union[pd.Series, pd.DataFrame], risk_free: float = 0.0, periods_per_year: int = 252, mar: float = 0.0) -> pd.Series:
    """Annualized Sortino ratio using downside deviation.

    `mar` is the minimum acceptable return per period (e.g., 0 for 0% daily).
    Returns a pandas Series indexed by asset (column)."""
    r = _to_frame(returns)
    # downside deviation per period
    excess = r - mar
    downside_sq = excess.copy()
    downside_sq[downside_sq > 0] = 0
    downside_var = (downside_sq ** 2).mean()
    downside_dev = np.sqrt(downside_var)

    # annualize
    ann_excess = (r.mean() * periods_per_year) - risk_free
    ann_downside = downside_dev * np.sqrt(periods_per_year)
    with np.errstate(divide='ignore', invalid='ignore'):
        sr = ann_excess / ann_downside
    return sr.squeeze()


def align_price_data(prices: pd.DataFrame, method: str = 'inner') -> pd.DataFrame:
    """Align multiple price series on a common Date index.

    method: 'inner' (intersection) or 'outer' (union). Forward-fills missing values after alignment.
    """
    if method not in ('inner', 'outer'):
        raise ValueError("method must be 'inner' or 'outer'")
    if method == 'inner':
        df = prices.dropna(how='any')
    else:
        df = prices.sort_index().ffill().bfill()
    return df


def summary_metrics(prices: pd.DataFrame, periods_per_year: int = 252, mar: float = 0.0, risk_free: float = 0.0) -> pd.DataFrame:
    """Compute a small summary table per asset: annual return, annual vol, Sharpe, Sortino.

    Uses log-returns for annual return calculation and standard deviation for volatility.
    """
    prices = prices.dropna(how='all')
    log_r = log_returns(prices)
    ann_return = log_r.mean() * periods_per_year
    ann_vol = log_r.std() * np.sqrt(periods_per_year)
    sr = sharpe_ratio(log_r, risk_free=risk_free, periods_per_year=periods_per_year)
    so = sortino_ratio(log_r, risk_free=risk_free, periods_per_year=periods_per_year, mar=mar)

    df = pd.DataFrame({
        'annual_return': ann_return.squeeze(),
        'annual_volatility': ann_vol.squeeze(),
        'sharpe': sr,
        'sortino': so,
    })
    return df


def rolling_sharpe(returns: Union[pd.Series, pd.DataFrame], window: int = 21, periods_per_year: int = 252) -> pd.DataFrame:
    """Compute a rolling (annualized) Sharpe ratio over a window (in periods).

    Returns the rolling mean divided by rolling std, annualized.
    """
    r = _to_frame(returns)
    roll_mean = r.rolling(window=window).mean()
    roll_std = r.rolling(window=window).std()
    # annualize numerator and denominator appropriately
    ann_mean = roll_mean * periods_per_year
    ann_std = roll_std * np.sqrt(periods_per_year)
    with np.errstate(divide='ignore', invalid='ignore'):
        rs = ann_mean / ann_std
    return rs
