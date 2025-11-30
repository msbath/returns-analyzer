# Daily Returns and Volatility Analyzer

A comprehensive Python toolkit for computing and analyzing daily returns, rolling volatility, and risk-adjusted performance metrics (Sharpe, Sortino ratios) for financial assets. Features data fetching from Yahoo Finance, caching, and rich visualization of volatility clustering, cumulative returns, and comparative performance across multiple assets.

## Features

- **Data Fetching**: Fetch adjusted close prices from Yahoo Finance with caching support.
- **Return Calculations**: Arithmetic and logarithmic returns with cumulative and rolling volatility.
- **Risk Metrics**: Annualized Sharpe and Sortino ratios, rolling Sharpe, rolling volatility.
- **Visualizations**: Cumulative returns, volatility clusters (shaded), rolling Sharpe, comparative performance, histograms, and QQ-plots.
- **CLI Tool**: Easy-to-use command-line interface for batch analysis.
- **Jupyter Support**: Interactive notebook example included.
- **CI/CD**: GitHub Actions workflow for automated testing.

## Prerequisites

- Python 3.8+
- pip or conda
- See `requirements.txt` for full dependencies.

## Installation

### Quick start (PowerShell)

```powershell
git clone https://github.com/sumee/returns-analyzer.git
cd returns-analyzer
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Development setup

```powershell
pip install -r requirements-dev.txt
```

## Usage

### Run analysis on two tickers

```powershell
python run_analyzer.py AAPL MSFT --start 2020-01-01 --end 2023-01-01 --window 21
```

### CLI Options

- `--return-type`: `log` (default) or `arithmetic` — return calculation type.
- `--save-csv`: save `prices.csv`, `returns.csv`, and `summary_metrics.csv` to output folder.
- `--show`: display plots interactively in matplotlib windows (blocking).
- `--window`: rolling window size (default 21).
- `--out`: output directory (default `outputs/`).

### Example with all options

```powershell
python run_analyzer.py AAPL MSFT GOOGL --start 2020-01-01 --end 2024-01-01 --window 21 --save-csv --show
```

### Outputs

Generated files saved to `outputs/` (by default):

**Data**
- `prices.csv`: raw adjusted close prices
- `returns.csv`: computed returns (log or arithmetic)
- `summary_metrics.csv`: annual return, volatility, Sharpe, Sortino per asset

**Plots**
- `cumulative_returns.png`: cumulative returns over time
- `rolling_volatility.png`: rolling (annualized) volatility
- `volatility_clusters.png`: volatility with high-volatility regions shaded
- `rolling_sharpe.png`: rolling Sharpe ratio
- `comparative_performance.png`: normalized price performance

## Project Structure

```
returns_analyzer/
  __init__.py          # Package exports
  data.py             # Data fetching (Yahoo Finance, caching, CSV I/O)
  metrics.py          # Returns, volatility, Sharpe, Sortino, rolling metrics
  plots.py            # Matplotlib visualization helpers
run_analyzer.py       # CLI entry point
notebooks/
  example_analysis.ipynb  # Jupyter notebook demo
tests/
  test_metrics.py      # Unit tests for metrics
  test_metrics_more.py # Additional metric tests
  test_visualizations.py  # Plotting tests
  test_plots.py       # Plot helper tests
```

## Key Functions

### returns_analyzer.metrics
- `arithmetic_returns()` — simple (pct_change) returns
- `log_returns()` — logarithmic returns
- `cumulative_returns()` — cumulative returns from periodic series
- `rolling_volatility()` — rolling annualized volatility
- `rolling_sharpe()` — rolling Sharpe ratio
- `sharpe_ratio()` — annualized Sharpe ratio
- `sortino_ratio()` — annualized Sortino ratio (downside deviation)
- `summary_metrics()` — summary table per asset

### returns_analyzer.plots
- `plot_cumulative_returns()` — line plot
- `plot_rolling_volatility()` — line plot
- `plot_volatility_clusters()` — volatility with shaded high-vol regions
- `plot_rolling_sharpe()` — rolling Sharpe line plot
- `plot_returns_histogram()` — histogram with KDE
- `plot_returns_qq()` — QQ-plot vs normal distribution
- `compare_assets_plot()` — normalized price comparison

## Testing

Run the test suite:

```powershell
python -m pytest -q
```

Or with coverage:

```powershell
python -m pytest --cov=returns_analyzer tests/
```

## Interactive Notebook

Open and run the Jupyter notebook to experiment interactively:

```powershell
jupyter notebook notebooks/example_analysis.ipynb
```

## CI/CD

This project includes GitHub Actions that automatically run tests on push and PR. See `.github/workflows/python-package.yml`.

## License

MIT License. See LICENSE file (to be added).

## References

- [Investopedia – Understanding Returns and Volatility](https://www.investopedia.com/)
- [QuantStart – Computing Returns in Python](https://www.quantstart.com/)
- Hull, Options, Futures, and Other Derivatives (introductory sections on returns)
