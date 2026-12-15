# CA bank reconciliation prototype

## What this does
A small, explainable fuzzy-matching demo that compares each bank line with ledger entries using:
- Amount: candidate must be within ₹1.00.
- Date: up to 5 calendar days of difference, with a higher score for closer dates.
- Narration: token-set similarity.
- Combined score: 55% date + 45% narration.

Statuses:
- `AUTO-SUGGESTED` (score ≥70 and ledger row not already used): proposed one-to-one pair.
- `HUMAN REVIEW` (score ≥50): staff must inspect ambiguity.
- `UNMATCHED`: no sufficiently confident candidate.

These are workflow labels, not approval decisions. The script never posts entries or changes books.

## Run it
Requires Python 3.9+ and pandas. For the best narration similarity install `rapidfuzz`:
```bash
python -m pip install pandas rapidfuzz
python reconcile.py
```
If `rapidfuzz` is unavailable, the script includes a standard-library `difflib` fallback. Results are written to `outputs/matching_results.csv` and `outputs/status_summary.csv`.

## Data source
Both CSV files in `data/` are **synthetic records created for this training exercise**. They are not sourced from a real bank, business, client, or public dataset and contain no personal or account identifiers.

## Outputs
- `outputs/matching_results.csv`: row-level proposed match, score and review reason.
- `outputs/status_summary.csv`: status counts.
- `outputs/reconciliation-dashboard.png`: high-level result chart.
- `outputs/demo-screenshot.png`: sample review-queue view.

## AI/tool use and manual checks
AI assistance was used to draft the project structure, explanation and prototype code. I manually checked that the script runs end-to-end, the generated result rows correspond to the supplied synthetic files, the amount gate is enforced, each ledger entry is suggested at most once, and the outputs are written. The data, assumptions and score thresholds are illustrative; they need validation with accounting professionals before any real use.

## Production safeguards still required
Bank-format adapters, encrypted storage, authenticated client portal, role-based access, retention/deletion policy, audit logging, duplicate/split-payment handling, reconciliation to opening/closing balances, tests on edge cases, and security/legal review.
