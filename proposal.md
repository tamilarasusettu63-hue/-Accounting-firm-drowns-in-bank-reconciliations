# Client proposal: Assisted bank reconciliation

**Prepared for:** Illustrative 120-client CA practice  
**Objective:** Reduce manual reconciliation time by 60% while retaining human approval.

## What we will deliver
1. A secure import workflow for CSV/XLSX bank statements and ledger exports, with format-specific mapping templates.
2. Normalization of dates, amounts, debit/credit signs and narrations.
3. Explainable one-to-one candidate matching using amount tolerance, date gap and narration similarity.
4. A review queue for uncertain, duplicate, split/combined and unmatched transactions.
5. Exportable reconciliation results and an audit log recording source file, suggested pair, score, reviewer decision and timestamp.
6. A pilot dashboard showing match coverage, review volume, exceptions and time saved.

## Timeline
**6 weeks:** Week 1 process/data mapping; Weeks 2–3 secure ingestion and matching prototype; Week 4 exception workflow and audit log; Week 5 pilot with 5–10 consenting clients; Week 6 validation, training and rollout recommendation.

## Indicative cost
**₹2.5–4.0 lakh one-time pilot implementation**, plus any separately agreed hosting, portal or ongoing support charges. This is a rough planning range, not a vendor quote; final scope depends on bank formats, integrations, security controls and GST/accounting software.

## Risks and controls
- **False matches:** amount/date/narration score is only a suggestion; staff approve every match and exceptions remain open.
- **Different formats:** start with the most common 3–5 bank formats; add adapters iteratively.
- **Data exposure:** use an authenticated client portal, encryption in transit/at rest, least-privilege access, retention limits and access logs; avoid email attachments for production data.
- **Poor source data:** flag missing dates, duplicate lines, reversals and split payments rather than forcing a match.
- **Accounting/GST errors:** no automated posting or GST conclusions in the pilot; qualified staff retain responsibility.

## How success will be measured
Baseline the current time for a representative set of reconciliations, then compare the pilot on the same client/sample mix. Primary target: **at least 60% reduction in staff reconciliation time**. Also track match precision after review, percentage auto-suggested, exception backlog, rework rate, late fees and audit-log completeness. Do not count a suggested match as correct until a reviewer confirms it.

**Decision requested:** Approve a 5–10 client pilot after security and data-processing review.
