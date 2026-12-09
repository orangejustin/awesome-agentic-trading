# Lab

[← Home](../README.md)

Tools for checking a claim yourself. Python 3.11 or newer; everything except the card extraction uses only the standard library. Run the commands from the repository root.

```bash
python -m tools.evalkit se --sr 5.6 --years 0.25            # standard error of a reported Sharpe
python -m tools.evalkit min-record --sr 1.0                 # years of record before a Sharpe separates from zero
python -m tools.evalkit diff-years --delta 0.5 --sr-low 0.5 --rho 0.9   # years to tell two agents apart
python -m tools.evalkit card-template                       # the report card an evaluation should publish
python tools/verify.py all                                  # re-resolve every arXiv id and repository (needs network)
```

- [`tools/evalkit`](../tools/evalkit/): Sharpe error bars, minimum record length, deflated Sharpe, paired bootstrap, budget ledger.
- [`tools/extract`](../tools/extract/): makes the [method cards](cards/index.md), one Claude API call per paper; a program drops any field whose quote is not in the paper.

For what the numbers mean, read [Reading a backtest](06-reading-a-backtest.md) and [Fair evaluation](04-fair-evaluation.md).
