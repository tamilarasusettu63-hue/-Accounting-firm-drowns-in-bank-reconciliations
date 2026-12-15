"""Explainable fuzzy bank-to-ledger matching demo. Uses synthetic sample data only."""
from pathlib import Path
import re
import pandas as pd
from rapidfuzz import fuzz

ROOT = Path(__file__).resolve().parent
BANK = ROOT / "data" / "sample_bank_statement.csv"
LEDGER = ROOT / "data" / "sample_ledger.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def clean(s):
    return re.sub(r"[^A-Z0-9 ]", " ", str(s).upper()).strip()

def score_pair(bank_row, ledger_row):
    # Amount is a hard gate (<= ₹1 difference); date allows up to 5 calendar days.
    amount_ok = abs(float(bank_row.amount) - float(ledger_row.amount)) <= 1.00
    day_gap = abs((pd.Timestamp(bank_row.date) - pd.Timestamp(ledger_row.date)).days)
    date_score = max(0, 100 - 20 * day_gap) if day_gap <= 5 else 0
    narration_score = fuzz.token_set_ratio(clean(bank_row.narration), clean(ledger_row.narration))
    if not amount_ok:
        return 0.0, day_gap, narration_score, False
    total = 0.55 * date_score + 0.45 * narration_score
    return round(total, 1), day_gap, narration_score, True

def main():
    bank = pd.read_csv(BANK, parse_dates=["date"])
    ledger = pd.read_csv(LEDGER, parse_dates=["date"])
    candidates = []
    used = set()
    for b in bank.itertuples(index=False):
        ranked = []
        for l in ledger.itertuples(index=False):
            score, gap, narr, amount_ok = score_pair(b, l)
            if amount_ok:
                ranked.append((score, gap, narr, l))
        ranked.sort(key=lambda x: x[0], reverse=True)
        best = ranked[0] if ranked else None
        second = ranked[1] if len(ranked) > 1 else None
        if best and best[0] >= 70 and best[3].ledger_id not in used:
            status = "AUTO-SUGGESTED"
            used.add(best[3].ledger_id)
            chosen = best
        elif best and best[0] >= 50:
            status, chosen = "HUMAN REVIEW", best
        else:
            status, chosen = "UNMATCHED", best
        candidates.append({
            "bank_id": b.bank_id, "bank_date": b.date.date().isoformat(),
            "bank_narration": b.narration, "bank_amount": b.amount,
            "suggested_ledger_id": chosen[3].ledger_id if chosen else "",
            "ledger_date": chosen[3].date.date().isoformat() if chosen else "",
            "ledger_narration": chosen[3].narration if chosen else "",
            "ledger_amount": chosen[3].amount if chosen else "",
            "score": chosen[0] if chosen else 0,
            "date_gap_days": chosen[1] if chosen else "",
            "narration_similarity": chosen[2] if chosen else "",
            "status": status,
            "review_reason": ("Check duplicate/ambiguous candidate" if status == "HUMAN REVIEW"
                              else "No confident one-to-one candidate" if status == "UNMATCHED"
                              else "Suggested match; approve before posting")
        })
    result = pd.DataFrame(candidates)
    result.to_csv(OUT / "matching_results.csv", index=False)
    counts = result.status.value_counts().to_dict()
    summary = pd.DataFrame([{"metric": k, "count": v} for k, v in counts.items()])
    summary.to_csv(OUT / "status_summary.csv", index=False)
    print(result[["bank_id","suggested_ledger_id","score","status"]].to_string(index=False))
    print("\\nStatus counts:", counts)
    print("Important: suggestions only; a staff member must approve every match.")

if __name__ == "__main__":
    main()
