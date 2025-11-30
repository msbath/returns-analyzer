"""Example runner script for the returns_analyzer project."""
import argparse
import os

import matplotlib.pyplot as plt

from returns_analyzer.data import fetch_yahoo
from returns_analyzer.metrics import log_returns, cumulative_returns, rolling_volatility, sharpe_ratio, sortino_ratio
from returns_analyzer.plots import plot_cumulative_returns, plot_rolling_volatility, compare_assets_plot


def main():
    p = argparse.ArgumentParser(description="Run returns and volatility analysis for tickers")
    p.add_argument("tickers", nargs='+', help="Ticker symbols, e.g. AAPL MSFT")
    p.add_argument("--start", default=None)
    p.add_argument("--end", default=None)
    p.add_argument("--window", type=int, default=21)
    p.add_argument("--out", default="outputs")
    p.add_argument("--return-type", choices=["log", "arithmetic"], default="log", help="Type of returns to compute")
    p.add_argument("--save-csv", action="store_true", help="Save fetched prices and returns to CSV in output folder")
    p.add_argument("--show", action="store_true", help="Display plots interactively after saving")
    args = p.parse_args()

    os.makedirs(args.out, exist_ok=True)

    prices = fetch_yahoo(args.tickers, start=args.start, end=args.end)
    if args.return_type == 'log':
        returns = log_returns(prices)
    else:
        from returns_analyzer.metrics import arithmetic_returns

        returns = arithmetic_returns(prices)
    cum = cumulative_returns(returns)
    vol = rolling_volatility(returns, window=args.window)
    # rolling Sharpe
    from returns_analyzer.metrics import rolling_sharpe

    rsh = rolling_sharpe(returns, window=args.window)

    if args.save_csv:
        prices.to_csv(os.path.join(args.out, "prices.csv"))
        returns.to_csv(os.path.join(args.out, "returns.csv"))
        # summary metrics
        from returns_analyzer.metrics import summary_metrics

        summary = summary_metrics(prices)
        summary.to_csv(os.path.join(args.out, "summary_metrics.csv"))

    # Metrics
    print("Sharpe ratios (annualized):")
    print(sharpe_ratio(returns))
    print("Sortino ratios (annualized):")
    print(sortino_ratio(returns))

    # Plots
    fig, ax = plt.subplots(figsize=(10, 5))
    plot_cumulative_returns(cum, ax=ax)
    fig.savefig(os.path.join(args.out, "cumulative_returns.png"), bbox_inches='tight')

    fig, ax = plt.subplots(figsize=(10, 5))
    plot_rolling_volatility(vol, ax=ax)
    fig.savefig(os.path.join(args.out, "rolling_volatility.png"), bbox_inches='tight')

    # volatility clusters
    fig, ax = plt.subplots(figsize=(10, 5))
    from returns_analyzer.plots import plot_volatility_clusters, plot_rolling_sharpe

    plot_volatility_clusters(vol, k=1.0, ax=ax)
    fig.savefig(os.path.join(args.out, "volatility_clusters.png"), bbox_inches='tight')

    # rolling sharpe
    fig, ax = plt.subplots(figsize=(10, 5))
    plot_rolling_sharpe(rsh, ax=ax)
    fig.savefig(os.path.join(args.out, "rolling_sharpe.png"), bbox_inches='tight')

    fig, ax = plt.subplots(figsize=(10, 5))
    compare_assets_plot(prices, ax=ax)
    fig.savefig(os.path.join(args.out, "comparative_performance.png"), bbox_inches='tight')

    print(f"Plots saved to {args.out}")

    if args.show:
        plt.show()


if __name__ == '__main__':
    main()
