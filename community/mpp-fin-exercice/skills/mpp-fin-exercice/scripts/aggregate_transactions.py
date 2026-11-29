#!/usr/bin/env python3
"""Aggregate Qonto list_transactions pages into monthly buckets for a year-end estimate.

Standard library only. Reads local JSON files, never opens a network connection, never writes.

Usage:
    python3 aggregate_transactions.py --own-iban FR76...1234 --own-iban FR76...5678 \
        --from 2026-01-01 --to 2026-12-31 page1.json page2.json ...

Each file is one saved list_transactions result: the raw API object with a `transactions` list,
or an MCP tool result whose text content holds that object. Transactions are deduplicated by id.

Output (JSON on stdout): per month and in total, the amounts of each bucket, the counterparties
with the largest totals per bucket, and the debits without an attachment. Buckets are a first
pass: the agent still reviews `financing_check` and `unclassified` with the user.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation

FINANCING = re.compile(r"\b(PRET|PR[EÊ]T|CCA|COMPTE COURANT|APPORT|CAPITAL|EMPRUNT)\b", re.I)
TAX_OFFICE = re.compile(r"\b(DGFIP|DGFiP|IMPOTS?|IMP[OÔ]TS?|TRESOR PUBLIC|SIE)\b", re.I)
INTERNAL_REF = re.compile(r"virement interne", re.I)
IBAN_RE = re.compile(r"^[A-Z]{2}\d{2}[A-Z0-9]{10,30}$")


def norm_iban(s):
    return re.sub(r"\s+", "", str(s or "")).upper()


def find_transactions(obj):
    """Return the transactions list wherever it sits in a saved tool result."""
    if isinstance(obj, dict):
        if isinstance(obj.get("transactions"), list):
            return obj["transactions"]
        for key in ("content", "result", "structuredContent", "data"):
            if key in obj:
                found = find_transactions(obj[key])
                if found is not None:
                    return found
        if obj.get("type") == "text" and isinstance(obj.get("text"), str):
            try:
                return find_transactions(json.loads(obj["text"]))
            except json.JSONDecodeError:
                return None
    if isinstance(obj, list):
        # A bare list of transactions (pages already merged).
        if obj and all(isinstance(i, dict) and "transaction_id" in i and "amount" in i
                       for i in obj):
            return obj
        for item in obj:
            found = find_transactions(item)
            if found is not None:
                return found
    return None


def ibans_in(tx):
    """Every IBAN-looking value stored under a key that mentions iban or account_number
    (Qonto: `income.counterparty_account_number`, `transfer.counterparty_account_number`)."""
    out = set()

    def walk(node, key=""):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, k)
        elif isinstance(node, list):
            for v in node:
                walk(v, key)
        elif isinstance(node, str) and ("iban" in key.lower() or "account_number" in key.lower()):
            n = norm_iban(node)
            if IBAN_RE.match(n):
                out.add(n)

    walk(tx)
    return out


def amount_of(tx):
    for key in ("amount", "local_amount"):
        v = tx.get(key)
        if isinstance(v, dict):
            v = v.get("value")
        if v is not None:
            try:
                return abs(Decimal(str(v)))
            except InvalidOperation:
                pass
    if tx.get("amount_cents") is not None:
        return abs(Decimal(str(tx["amount_cents"]))) / 100
    return None


def classify(tx, own_ibans, own_name):
    side = (tx.get("side") or "").lower()
    text = " ".join(str(tx.get(k) or "") for k in ("label", "reference", "note"))
    label = str(tx.get("label") or "")
    other = ibans_in(tx)
    if (other & own_ibans) or INTERNAL_REF.search(text) or (own_name and label.strip().upper() == own_name):
        return "internal"
    if side == "credit":
        # A card refund or a Qonto fee credit note reduces the matching expense: never revenue.
        if (tx.get("operation_type") or "").lower() in ("card", "qonto_fee"):
            return "refund"
        if FINANCING.search(text):
            return "financing_check"
        if TAX_OFFICE.search(text):
            # VAT or tax refunds (often "REMB ... DGFIP"): never revenue
            return "tax_office_in"
        return "revenue_candidate"
    if side == "debit":
        if TAX_OFFICE.search(text):
            return "tax_office_out"
        if FINANCING.search(text):
            return "financing_check"
        return "expense_candidate"
    return "unclassified"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--own-iban", action="append", default=[], help="IBAN of one of the company's accounts")
    ap.add_argument("--own-name", default="", help="company name as Qonto writes it in internal transfer labels")
    ap.add_argument("--from", dest="date_from", default="")
    ap.add_argument("--to", dest="date_to", default="")
    ap.add_argument("--top", type=int, default=8)
    a = ap.parse_args()

    own = {norm_iban(i) for i in a.own_iban}
    own_name = a.own_name.strip().upper()
    seen, skipped = {}, defaultdict(int)
    for path in a.files:
        with open(path, encoding="utf-8") as fh:
            txs = find_transactions(json.load(fh))
        if txs is None:
            print(f"no transactions list found in {path}", file=sys.stderr)
            continue
        for tx in txs:
            tid = tx.get("id") or tx.get("transaction_id")
            if tid:
                seen[tid] = tx

    months = defaultdict(lambda: defaultdict(Decimal))
    totals = defaultdict(Decimal)
    counts = defaultdict(int)
    by_party = defaultdict(lambda: defaultdict(Decimal))
    vat_qonto = defaultdict(Decimal)
    no_receipt = Decimal(0)
    no_receipt_n = 0
    for tx in seen.values():
        status = (tx.get("status") or "completed").lower()
        if status in ("declined", "reversed"):
            skipped[status] += 1
            continue
        date = str(tx.get("settled_at") or tx.get("emitted_at") or "")[:10]
        if (a.date_from and date < a.date_from) or (a.date_to and date > a.date_to):
            skipped["out_of_window"] += 1
            continue
        amt = amount_of(tx)
        if amt is None:
            skipped["no_amount"] += 1
            continue
        bucket = classify(tx, own, own_name)
        months[date[:7]][bucket] += amt
        totals[bucket] += amt
        counts[bucket] += 1
        by_party[bucket][str(tx.get("label") or "?")[:60]] += amt
        try:
            vat_qonto[bucket] += abs(Decimal(str(tx.get("vat_amount") or 0)))
        except InvalidOperation:
            pass
        if bucket == "expense_candidate" and not tx.get("attachment_ids") and tx.get("attachment_required", True):
            no_receipt += amt
            no_receipt_n += 1

    out = {
        "transactions": len(seen),
        "skipped": dict(skipped),
        "totals": {k: str(v) for k, v in sorted(totals.items())},
        "counts": dict(counts),
        "qonto_vat_amount_not_reliable": {k: str(v) for k, v in vat_qonto.items()},
        "expenses_without_attachment": {"total": str(no_receipt), "count": no_receipt_n},
        "by_month": {m: {k: str(v) for k, v in b.items()} for m, b in sorted(months.items())},
        "top_counterparties": {
            b: [[p, str(v)] for p, v in sorted(d.items(), key=lambda kv: -kv[1])[: a.top]]
            for b, d in by_party.items()
        },
    }
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
