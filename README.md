# statement-reconciliation

Reconcile balance-sheet equations and cash-flow roll-forwards with configurable tolerances.

## Why use it

Input a list of statements, each with type balance_sheet (assets, liabilities, equity) or cash_flow (opening, operating, investing, financing, other, closing). Use signed flows and include disclosed FX/other adjustments in other. Input must already use the same currency, scale, year, consolidation and entity. Audits exact gaps against absolute tolerance; missing fields are errors, never zero-filled. A failing equation is a data-quality finding, not a fraud verdict.

## Run

Python 3.11+; no dependencies or network access. Clone this repository, then run:

```bash
python statement_reconciliation.py example.json
python -m unittest discover -v
```

Input is a JSON object with the fields in `example.json`. Use `-` for stdin.
Results are JSON; decimal monetary results are emitted as exact decimal strings.
Exit status: 0 no findings, 1 audit findings (inspect the `issues` array), 2 invalid input.
Import `audit(data)` for the same functionality as the CLI.

Synthetic input only; use authorized sources and verify conventions against the vendor or issuer.
This tool does not supply market data, make trades, or provide investment advice. No warranty.

## License
MIT.
