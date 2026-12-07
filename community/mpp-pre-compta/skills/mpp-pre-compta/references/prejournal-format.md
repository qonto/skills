# Pre-journal format

The pre-journal uses the layout of the French "fichier des écritures comptables" (FEC) so that any accounting
software, and any accountant's tool, can import it. It is not a FEC: see SKILL.md, "What the pre-journal is not".

Sources for the layout:
- LPF art. A47 A-1 (content and format of the FEC), Légifrance:
  https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027804775
- BOFiP BOI-CF-IOR-60-40-20 (field definitions and examples):
  https://bofip.impots.gouv.fr/bofip/9028-PGP.html/identifiant=BOI-CF-IOR-60-40-20-20170607

## File

- Name: `PREJOURNAL_<SIREN or org slug>_<YYYYMMDD from>_<YYYYMMDD to>.txt`. Deliberately not the legal FEC name
  (`<SIREN>FEC<closing date>`), so nobody mistakes it for one.
- First line: the 18 field names below, in this order.
- One line per entry line. Fields separated by a tab (the text allows a tab or a pipe; use a pipe only if the user's
  software asks for it).
- UTF-8 without byte order mark, lines ending with a line feed. If the target software wants ISO 8859-15, convert
  before import.
- Inside text fields, replace any tab, pipe or line break with a space.

## The 18 fields

| # | Field | What the skill writes |
|---|---|---|
| 1 | JournalCode | `BQ` for bank entries, `AC` for purchases booked from a shared invoice (SKILL.md step 3.2) |
| 2 | JournalLib | `Banque Qonto` or `Achats` |
| 3 | EcritureNum | `BQ000001`, `BQ000002`... and `AC000001`... in date order, one number per entry, never reused |
| 4 | EcritureDate | Bank entry: `settled_at` date. AC entry: invoice date, or the last day of the period when the invoice is dated after it for fees of the period (Qonto invoices a month's fees on the 1st of the next month; SKILL.md step 3.2). An AC entry dated outside the period is not written in this file: the export of its own period carries it. Format `YYYYMMDD` |
| 5 | CompteNum | 6-digit account from `pcg-mapping.md` (or the user's own sub-account) |
| 6 | CompteLib | Official PCG label of that account (or the user's label for their own sub-account) |
| 7 | CompAuxNum | Supplier or client code on 401000 / 411000 lines only (for example `QONTO`), empty otherwise |
| 8 | CompAuxLib | Supplier or client name on those lines, empty otherwise |
| 9 | PieceRef | BQ entry: the Qonto `transaction_id`. AC entry: the supplier invoice number, or the attachment id if the invoice has none |
| 10 | PieceDate | Invoice date when a supplier or client invoice is known, otherwise `emitted_at` |
| 11 | EcritureLib | Counterparty, then a short label, then the invoice number if known. 60 characters is a sensible maximum |
| 12 | Debit | Amount with a decimal comma and two decimals, `0,00` when the line is a credit |
| 13 | Credit | Same, `0,00` when the line is a debit |
| 14 | EcritureLet | Empty (no lettering in a pre-journal) |
| 15 | DateLet | Empty |
| 16 | ValidDate | Empty: these entries are proposals, not validated entries |
| 17 | Montantdevise | Only when `local_currency` is not EUR, on the expense or revenue line: `local_amount` with a decimal comma, negative when the line is a credit |
| 18 | Idevise | Only then: `local_currency` (ISO code, for example `USD`) |

Fields the skill has nothing for stay empty, never filled with zeros or spaces (BOFiP BOI-CF-IOR-60-40-20). Debit and
Credit are the exception: both are always written, one of them `0,00`, as in the BOFiP examples.

## Entry patterns

Amounts are illustrative. Accounts and labels come from `pcg-mapping.md`.

Card payment of 120,00 EUR including 20,00 EUR deductible VAT, software subscription:

```
JournalCode  EcritureNum  CompteNum  CompteLib                           PieceRef           Debit    Credit
BQ           BQ000014     613500     Locations mobilières                <transaction_id>   100,00   0,00
BQ           BQ000014     445660     TVA sur autres biens et services    <transaction_id>   20,00    0,00
BQ           BQ000014     512000     Banques                             <transaction_id>   0,00     120,00
```

Client payment of 1 200,00 EUR for a service invoiced 1 000,00 EUR plus 200,00 EUR VAT:

```
BQ  BQ000015  512000  Banques                 <transaction_id>  1200,00  0,00
BQ  BQ000015  706000  Prestations de services <transaction_id>  0,00     1000,00
BQ  BQ000015  445710  TVA collectée           <transaction_id>  0,00     200,00
```

Train ticket of 89,00 EUR, VAT not deductible (passenger transport):

```
BQ  BQ000016  625100  Voyages et déplacements  <transaction_id>  89,00  0,00
BQ  BQ000016  512000  Banques                  <transaction_id>  0,00   89,00
```

Qonto monthly invoice of 36,00 EUR (30,00 plus 6,00 VAT) attached to three fee lines of 29,00, 4,00 and 3,00 EUR:

```
AC  AC000003  627000  Services bancaires et assimilés     <invoice number>   30,00  0,00
AC  AC000003  445660  TVA sur autres biens et services    <invoice number>   6,00   0,00
AC  AC000003  401000  Fournisseurs  (CompAuxNum QONTO)    <invoice number>   0,00   36,00
BQ  BQ000017  401000  Fournisseurs  (CompAuxNum QONTO)    <transaction_id 1> 29,00  0,00
BQ  BQ000017  512000  Banques                             <transaction_id 1> 0,00   29,00
BQ  BQ000018  401000  ...                                 <transaction_id 2> 4,00   0,00
BQ  BQ000018  512000  ...                                 <transaction_id 2> 0,00   4,00
BQ  BQ000019  401000  ...                                 <transaction_id 3> 3,00   0,00
BQ  BQ000019  512000  ...                                 <transaction_id 3> 0,00   3,00
```

401000 QONTO nets to zero here. If it does not, leave the balance and report it.

One 120,00 EUR invoice (100,00 plus 20,00 VAT) dated 10 October, paid in four instalments of 30,00 EUR, two in October
and two in November. October export:

```
AC  AC000004  6xxxxx  <expense account>                   <invoice number>   100,00  0,00
AC  AC000004  445660  TVA sur autres biens et services    <invoice number>   20,00   0,00
AC  AC000004  401000  Fournisseurs  (CompAuxNum SUPPLIER) <invoice number>   0,00    120,00
BQ  BQ000023  401000  Fournisseurs  (CompAuxNum SUPPLIER) <transaction_id 1> 30,00   0,00
BQ  BQ000023  512000  Banques                             <transaction_id 1> 0,00    30,00
BQ  BQ000024  401000  ...                                 <transaction_id 2> 30,00   0,00
BQ  BQ000024  512000  ...                                 <transaction_id 2> 0,00    30,00
```

November export: no AC entry for this invoice, two BQ entries of the same shape (401000 debit 30,00 against 512000),
and a gaps row "purchase booked in the export covering 10 October". Once both files are imported, 401000 SUPPLIER is
at zero.

Service bought from an EU supplier with no VAT on the invoice, 100,00 EUR, reverse charge at 20 %:

```
Company deducting VAT in full:
BQ  BQ000025  6xxxxx  <expense account>                   <transaction_id>  100,00  0,00
BQ  BQ000025  445660  TVA sur autres biens et services    <transaction_id>  20,00   0,00
BQ  BQ000025  445200  TVA due intracommunautaire          <transaction_id>  0,00    20,00
BQ  BQ000025  512000  Banques                             <transaction_id>  0,00    100,00

Company under franchise en base (no deduction):
BQ  BQ000025  6xxxxx  <expense account>                   <transaction_id>  120,00  0,00
BQ  BQ000025  445200  TVA due intracommunautaire          <transaction_id>  0,00    20,00
BQ  BQ000025  512000  Banques                             <transaction_id>  0,00    100,00
```

VAT position unknown: as the first block, with 471000 in place of 445660 and the question in the trace file.

Internal transfer of 5 000,00 EUR from the main account (512100) to a savings account (512200), two legs:

```
BQ  BQ000020  580000  Virements internes  <transaction_id leg 1>  5000,00  0,00
BQ  BQ000020  512100  Banques             <transaction_id leg 1>  0,00     5000,00
BQ  BQ000021  512200  Banques             <transaction_id leg 2>  5000,00  0,00
BQ  BQ000021  580000  Virements internes  <transaction_id leg 2>  0,00     5000,00
```

Unknown debit of 1 240,00 EUR:

```
BQ  BQ000022  471000  Comptes d'attente  <transaction_id>  1240,00  0,00
BQ  BQ000022  512000  Banques            <transaction_id>  0,00     1240,00
```

The examples above are aligned with spaces for reading. The file itself has all 18 fields, tab separated.

## Checks before writing the file

1. Every entry: total debit = total credit, to the cent.
2. The file: total debit = total credit.
3. Each 512 sub-account: debits minus credits = the net movement of that Qonto account over the period, which is
   also closing minus opening balance as rebuilt from `settled_balance` (SKILL.md check 2.4).
4. 580000 nets to zero, or each open leg is in the gaps table.
5. No line uses an account absent from `pcg-mapping.md` unless it is the user's own sub-account.
6. No presigned URL anywhere in the file or in the trace file.

## Trace file

`PREJOURNAL_<...>_trace.csv`, comma separated, UTF-8, one row per entry, header first:

`EcritureNum,qonto_id,transaction_id,attachment_ids,supplier_invoice_id,account,confidence,reason,question`

- `attachment_ids`: Qonto attachment ids joined with a semicolon. Ids only, never a URL.
- `confidence`: high, medium or low.
- `question`: empty unless the line needs an answer (all 471000 lines do).

This is the file a reviewer opens next to the pre-journal: every entry number leads back to the Qonto transaction,
its documents and the reason for the account.
