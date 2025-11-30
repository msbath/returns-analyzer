"""Plotting utilities for returns and volatility analysis."""
from typing import Optional

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set(style="darkgrid")


def plot_cumulative_returns(cum_returns: pd.DataFrame, title: Optional[str] = None, ax: Optional[plt.Axes] = None):
    ax = ax or plt.gca()
    cum_returns.plot(ax=ax)
    ax.set_ylabel("Cumulative Return")
    ax.set_title(title or "Cumulative Returns")
    return ax


def plot_rolling_volatility(vol: pd.DataFrame, title: Optional[str] = None, ax: Optional[plt.Axes] = None):
    ax = ax or plt.gca()
    vol.plot(ax=ax)
    ax.set_ylabel("Volatility (ann.)")
    ax.set_title(title or "Rolling Volatility")
    return ax


def plot_volatility_clusters(vol: pd.DataFrame, k: float = 1.0, title: Optional[str] = None, ax: Optional[plt.Axes] = None):
    """Highlight periods where volatility is above mean + k * std for each series.

    Shades regions of high volatility on the provided Axes and plots the volatility.
    """
    ax = ax or plt.gca()
    vol.plot(ax=ax, alpha=0.9)
    mean = vol.mean()
    std = vol.std()

    # For each column, shade periods where vol > mean + k*std
    for col in vol.columns:
        thresh = mean[col] + k * std[col]
        high = vol[col] > thresh
        # find contiguous regions
        if high.any():
            # convert to integer groups
            grp = (high != high.shift(1)).cumsum()
            for g in grp[high].unique():
                region = (grp == g) & high
                if region.any():
                    start = vol.index[region.argmax()]
                    end = vol.index[len(region) - 1 - region[::-1].argmax()]
                    ax.axvspan(start, end, alpha=0.1)

    ax.set_ylabel("Volatility (ann.)")
    ax.set_title(title or f"Volatility and clusters (k={k})")
    return ax


def plot_rolling_sharpe(rs: pd.DataFrame, title: Optional[str] = None, ax: Optional[plt.Axes] = None):
    ax = ax or plt.gca()
    rs.plot(ax=ax)
    ax.set_ylabel("Rolling Sharpe (ann.)")
    ax.set_title(title or "Rolling Sharpe Ratio")
    return ax


def plot_returns_histogram(returns: pd.DataFrame, bins: int = 50, title: Optional[str] = None, ax: Optional[plt.Axes] = None):
    ax = ax or plt.gca()
    if isinstance(returns, pd.DataFrame):
        for col in returns.columns:
            sns.histplot(returns[col].dropna(), bins=bins, kde=True, stat="density", alpha=0.5, ax=ax, label=col)
        ax.legend()
    else:
        sns.histplot(returns.dropna(), bins=bins, kde=True, stat="density", ax=ax)
    ax.set_title(title or "Returns Distribution")
    return ax


def plot_returns_qq(returns: pd.Series, ax: Optional[plt.Axes] = None, title: Optional[str] = None):
    """QQ-plot of returns against a normal distribution."""
    import scipy.stats as stats

    ax = ax or plt.gca()
    stats.probplot(returns.dropna(), dist="norm", plot=ax)
    ax.set_title(title or "QQ-plot of Returns")
    return ax


def compare_assets_plot(price_df: pd.DataFrame, title: Optional[str] = None, ax: Optional[plt.Axes] = None):
    """Plot normalized price performance for multiple assets (starting at 1)."""
    ax = ax or plt.gca()
    norm = price_df / price_df.iloc[0]
    norm.plot(ax=ax)
    ax.set_ylabel("Normalized Price (start=1)")
    ax.set_title(title or "Comparative Performance")
    return ax
