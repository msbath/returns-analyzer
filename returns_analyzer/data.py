"""Data fetching utilities for returns_analyzer
"""
import os
from typing import Optional, Union, List

import pandas as pd
import yfinance as yf


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def fetch_yahoo(
    tickers: Union[str, List[str]],
    start: Optional[str] = None,
    end: Optional[str] = None,
    interval: str = "1d",
    cache: bool = True,
    cache_dir: str = "data",
) -> pd.DataFrame:
    """Fetch adjusted close prices from Yahoo Finance.

    Returns a DataFrame with DatetimeIndex and columns for each ticker's adjusted close.
    """
    ensure_dir(cache_dir)
    tick_str = "+".join(tickers) if isinstance(tickers, (list, tuple)) else tickers
    cache_file = os.path.join(cache_dir, f"yfinance_{tick_str}_{interval}.csv")

    if cache and os.path.exists(cache_file):
        try:
            df = pd.read_csv(cache_file, index_col=0, parse_dates=True)
            return df
        except Exception:
            pass

    data = yf.download(tickers, start=start, end=end, interval=interval, progress=False, threads=True)

    # yfinance returns a MultiIndex if multiple tickers; prefer the 'Adj Close' series
    if isinstance(tickers, (list, tuple)):
        if "Adj Close" in data:
            df = data["Adj Close"].dropna(how="all")
        else:
            df = data["Close"].dropna(how="all")
    else:
        # single ticker: Series -> DataFrame
        if "Adj Close" in data.columns:
            df = data[["Adj Close"]].rename(columns={"Adj Close": tickers})
        elif "Close" in data.columns:
            df = data[["Close"]].rename(columns={"Close": tickers})
        else:
            df = data[[data.columns[-1]]]

    if cache:
        try:
            df.to_csv(cache_file)
        except Exception:
            pass

    return df


def save_csv(df: pd.DataFrame, path: str) -> None:
    ensure_dir(os.path.dirname(path) or ".")
    df.to_csv(path)


def load_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path, index_col=0, parse_dates=True)
