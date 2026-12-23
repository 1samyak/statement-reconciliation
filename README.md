# Statement Reconciliation

When a parser extracts a balance sheet or cash-flow statement, check that the numbers still add up before importing them into a database.

```bash
python statement_reconciliation.py example.json
```

The sample checks two equations:

- Assets 100 = liabilities 60 + equity 40
- Closing cash 116 = opening cash 100 + operating 30 - investing 10 - financing 5 + other 1

Both have a difference of 0. Each output row contains reported and computed amounts, their signed difference, the statement type and original row index.

The `statements` list accepts either `balance_sheet` (`assets`, `liabilities`, `equity`) or `cash_flow` (`opening`, `operating`, `investing`, `financing`, `other`, `closing`). Use signed cash flows, including disclosed FX or other adjustments in `other`. Set an absolute `tolerance` in the same units as the numbers.

Amounts must already share a currency and scale and refer to the same entity, period and consolidation scope. Missing fields are errors, never filled with zero. A discrepancy merits checking source extraction and accounting conventions; it isn't evidence of fraud by itself.

Python 3.11+, no dependencies. Use `-` for JSON stdin or import `audit(data)`. Exit 0: within tolerance; 1: gap detected; 2: invalid input.

```bash
python -m unittest discover -v
```

MIT license.
