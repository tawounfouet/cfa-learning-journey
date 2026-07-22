# Architecture

```text
Documents sources
      ↓
accounting  →  journal, ledger, trial balance, adjustments, closing
      ↓
statements  →  income statement, balance sheet, cash flow, equity
      ↓
ratios      →  liquidity, solvency, profitability, efficiency, DuPont
      ↓
analysis    →  common-size, trends, reconciliation, diagnosis
      ↓
quality     →  accruals, red flags, Beneish M-score
      ↓
standards   →  IFRS/US GAAP comparison and analyst adjustments
```

The package keeps educational models explicit and auditable. Core calculations are pure functions where possible; orchestration lives in `FinancialAnalyzer`.
