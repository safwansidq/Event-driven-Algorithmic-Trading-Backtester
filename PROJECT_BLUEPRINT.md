# Project Blueprint: Event-Driven Algorithmic Trading Backtester

## 1. Project Overview & Goal
Build a command-line backtesting engine in Python that replays historical price bars one at a time, lets a pluggable trading strategy react to each bar, simulates order fills with costs, and reports performance metrics. The point is NOT to find a profitable strategy. The point is clean software architecture: abstract interfaces, dataclasses, an event loop, tests, a CLI, and a package someone else can install and run.

What this project teaches you: OOP design (abstract base classes, composition), dataclasses, the Strategy pattern, event-driven loops, pytest, logging, config files, CLI design, packaging, git discipline, and basic quant finance math (returns, Sharpe, drawdown).

## 2. Tech Stack & Dependencies
* Language: Python 3.10+
* Data: pandas, numpy
* Market data: yfinance (daily bars, cached to CSV)
* Plotting: matplotlib (equity curve in the report) - keep it simple
* Config: PyYAML
* CLI: argparse (standard library)
* Testing: pytest
* Packaging: pyproject.toml
* Dev tools (optional): ruff for linting, black for formatting

---

## 3. Directory & File Architecture

```
backtester/
|-- pyproject.toml
|-- README.md
|-- LEARNING_LOG.md
|-- .cursorrules
|-- .gitignore                      # ignore .venv, __pycache__, data/cache
|-- config/
|   `-- example.yaml                # ticker, dates, strategy params, costs
|-- data/
|   `-- cache/                      # cached CSVs from yfinance (gitignored)
|-- src/
|   `-- backtester/
|       |-- __init__.py
|       |-- events.py               # Bar, Signal, Order, Fill dataclasses
|       |-- data_handler.py         # DataHandler ABC + CSV/yfinance implementation
|       |-- strategy.py             # Strategy ABC + SMACrossover (+ RSI later)
|       |-- portfolio.py            # cash, positions, equity curve, order sizing
|       |-- execution.py            # ExecutionHandler: fills, slippage, commission
|       |-- engine.py               # Backtester: the event loop
|       |-- metrics.py              # Sharpe, max drawdown, CAGR, volatility
|       |-- report.py               # equity curve plot + summary table
|       `-- cli.py                  # argparse entry point
|-- scripts/
|   `-- vectorized_baseline.py      # simple pandas SMA crossover for validation
`-- tests/
    |-- test_events.py
    |-- test_strategy.py
    |-- test_portfolio.py
    |-- test_execution.py
    |-- test_metrics.py
    |-- test_engine.py
    `-- test_no_lookahead.py        # the most important test in the project
```

---

## 4. Core Design

### 4.1 Data flow (one bar)
1. DataHandler yields the next Bar (date, open, high, low, close, volume).
2. Engine gives the Bar to the Strategy.
3. Strategy returns zero or one Signal (for example LONG, EXIT).
4. Portfolio turns the Signal into an Order (sizing: how many shares).
5. ExecutionHandler turns the Order into a Fill (price, quantity, commission, slippage).
6. Portfolio updates cash and positions from the Fill.
7. Portfolio records the equity value for this bar (mark-to-market at close).

Decide yourself whether you use an explicit event queue (collections.deque of event objects) or direct method calls between components. Both are valid. Write down why you chose one in LEARNING_LOG.md.

### 4.2 Fill timing (important, read twice)
Two fill modes, configurable:
* `next_open` (default, realistic): a signal generated from bar t is filled at the OPEN of bar t+1. You can never trade at a price you only knew after the fact.
* `close` (validation mode): a signal from bar t is filled at the CLOSE of bar t. This is slightly unrealistic, but it is exactly what a simple vectorized pandas backtest assumes, so you need it to prove your engine matches the baseline.

### 4.3 Position rules for version 1
* Long-only, one asset, fully invested or flat (100% of equity when long).
* Fractional shares allowed (keeps validation against the baseline exact).
* Starting capital configurable (default 100,000).

### 4.4 Costs
* Commission: fixed amount per trade or percentage of trade value (configurable).
* Slippage: basis points applied against you (buys fill higher, sells fill lower).

### 4.5 Metrics (formulas)
* Daily return: r_t = equity_t / equity_(t-1) - 1
* Annualized volatility: std(r) * sqrt(252)
* Sharpe ratio (risk-free rate = 0 for v1): mean(r) / std(r) * sqrt(252)
* CAGR: (final_equity / initial_equity) ** (252 / number_of_bars) - 1
* Max drawdown: min(equity / running_max(equity) - 1)
* Also report: total return, number of trades, win rate.

---

## 5. Key Functional Requirements

1. **Data loading:** Fetch daily bars for a ticker and date range with yfinance, cache to CSV, reuse the cache on later runs. Clean missing values. Note: check whether prices are split/dividend adjusted and write down what you chose.
2. **Strategy interface:** An abstract `Strategy` class with one abstract method that receives a Bar and returns a Signal or None. Strategies keep their own internal state (for example a rolling window of closes). They can only see bars up to and including the current one.
3. **SMA crossover strategy:** Fast and slow window parameters. Long when fast SMA > slow SMA, flat otherwise. No signal until enough bars exist.
4. **Portfolio:** Tracks cash, position size, and the equity curve. Equity = cash + position * latest close.
5. **Execution simulation:** Supports both fill modes, commission, and slippage.
6. **Metrics module:** Pure functions that take an equity curve and return numbers. Fully unit tested against hand-calculated examples.
7. **Report:** Equity curve chart (and buy and hold for comparison), metrics table, saved to an output folder.
8. **CLI:** `python -m backtester --config config/example.yaml` or flags like `--ticker AAPL --strategy sma_crossover --fast 20 --slow 50`.
9. **Logging:** Use the logging module (not print) for engine events, with a verbosity flag.

---

## 6. Phased Implementation Roadmap

Each phase has an acceptance test. Do not start the next phase until the current one passes it.

* **Phase 0 - Setup (half a day)**
  * Create repo, virtual environment, pyproject.toml, .gitignore, folder skeleton.
  * Fetch AAPL daily data with yfinance, cache to CSV, load it back into pandas.
  * Write the event-loop pseudocode as comments before any real code.
  * Acceptance: you can load the CSV and print its shape and date range.

* **Phase 1 - Vectorized baseline (1-2 days)**
  * `scripts/vectorized_baseline.py`: compute SMA fast/slow in pandas, derive a position series (shifted so you never use future info), compute strategy returns, equity curve, and the metrics.
  * Acceptance: you have a baseline equity curve and numbers (final equity, Sharpe, max drawdown) saved for later comparison.

* **Phase 2 - Events and interfaces (1-2 days)**
  * `events.py` dataclasses. `DataHandler` and `Strategy` abstract classes. SMACrossover implementation.
  * Acceptance: pytest tests pass for the dataclasses and for the strategy on a tiny hand-made price series where you know the expected signals.

* **Phase 3 - Portfolio and execution (2-3 days)**
  * Portfolio (cash, positions, equity), ExecutionHandler with `close` fill mode first, zero costs.
  * Acceptance: unit tests for buying, selling, and equity updates with hand-calculated numbers.

* **Phase 4 - The engine and baseline parity (2-3 days)**
  * Backtester event loop connecting everything.
  * Acceptance: with `close` fill mode and zero costs, engine final equity matches the vectorized baseline within a tiny tolerance (e.g. 1e-6 relative). If it does not match, find out why. This debugging session is the most valuable part of the project.

* **Phase 5 - Realism (2 days)**
  * `next_open` fill mode (make it the default), commission, slippage.
  * Acceptance: results change in the expected direction (costs reduce returns), and tests cover both fill modes.

* **Phase 6 - Metrics, report, CLI (2-3 days)**
  * `metrics.py` with unit tests, `report.py`, `cli.py`, YAML config, logging.
  * Acceptance: one CLI command produces a saved equity-curve plot and a metrics table.

* **Phase 7 - The no-lookahead test (1 day)**
  * `test_no_lookahead.py`: prove that changing prices in the future (bars after t) cannot change any decision made at bar t. One approach: run the engine on the full series and on a series truncated at bar t, and assert that the signals up to t are identical.
  * Acceptance: the test passes, and you also deliberately introduce a look-ahead bug (for example using `shift(-1)`) in a copy and confirm the test catches it.

* **Phase 8 - Polish (1-2 days)**
  * README with install instructions, usage example, equity curve screenshot, architecture diagram or explanation, and a "limitations" section (single asset, long-only, daily bars, no survivorship-bias handling, no dividends model).
  * GitHub Actions workflow that runs pytest on every push (optional now, required for project 3).
  * Acceptance: a stranger can clone the repo, follow the README, and reproduce your results.

### Stretch goals (only if ahead of schedule, otherwise skip)
* Second strategy (RSI mean reversion) to prove the interface works.
* Multiple tickers in one run.
* Short selling and position sizing rules.
* Parameter sweep over fast/slow windows with a heatmap of Sharpe (and a note on overfitting).

---

## 7. Common Traps

1. **Look-ahead bias:** using information from bar t+1 (or later) at bar t. Includes subtle versions: normalizing with whole-series statistics, or computing indicators on the full DataFrame and then iterating.
2. **Off-by-one errors in the shift:** the most common reason baseline parity fails.
3. **Tuning for profit:** adjusting the strategy until the curve looks good. Out of scope. A boring strategy with correct architecture beats a "profitable" mess.
4. **Floating point comparisons:** compare equity curves with a tolerance, not with `==`.
5. **Mixing data and logic:** the Strategy should not know where data comes from, and the DataHandler should not know what the strategy does.
6. **Skipping tests "until the end":** write each test right after its component.

---

## 8. Definition of Done
* One CLI command runs a backtest and produces a plot and metrics.
* Engine matches the vectorized baseline in `close` mode with zero costs.
* `next_open` is the default fill mode, with costs working.
* Test suite passes, including the no-lookahead test.
* README is complete and honest about limitations.
* You can explain every file in this repo out loud without looking at it.

## 9. Resources
* Corey Schafer, Python OOP playlist (YouTube)
* Python docs: `abc`, `dataclasses`, `logging`, `argparse`
* Real Python: "Data Classes in Python", "Effective Python Testing with pytest"
* pytest docs: "Get Started"
* refactoring.guru: Strategy pattern
* Investopedia: SMA, Sharpe ratio, maximum drawdown
* Optional book: Yves Hilpisch, *Python for Finance* (the vectorized backtesting chapters help for Phase 1)
* Optional reading: how open-source event-driven backtesters (backtrader, zipline-reloaded) structure their code. Read for ideas after you've built your own, not before.
